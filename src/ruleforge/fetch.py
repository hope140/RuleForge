from __future__ import annotations

import hashlib
import json
import tempfile
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

from .model import Rule, Source
from .magicrule import resolve_resource
from .parsers import ParseResult, parse_resource


class FetchError(RuntimeError):
    pass


@dataclass(frozen=True)
class FetchedResource:
    source: Source
    text: str
    sha256: str
    from_cache: bool
    resolved_url: str = ""

    @cached_property
    def parsed(self) -> ParseResult:
        return parse_resource(self.text, self.source)

    @cached_property
    def unsupported_mihomo_rules(self) -> tuple[Rule, ...]:
        unsupported = []
        for rule in self.parsed.rules:
            try:
                rule.to_mihomo()
            except ValueError:
                unsupported.append(rule)
        return tuple(unsupported)


def _cache_path(cache_dir: Path, url: str) -> Path:
    key = hashlib.sha256(url.encode("utf-8")).hexdigest()[:24]
    return cache_dir / f"{key}.txt"


def _decode_rules(raw: bytes, source_id: str) -> str:
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise FetchError(f"{source_id}: invalid UTF-8 at byte {exc.start}") from exc


def _replace_cache_file(path: Path, data: bytes) -> None:
    stream = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    temporary = Path(stream.name)
    try:
        with stream:
            stream.write(data)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def _download(url: str, source_id: str, timeout: float, max_bytes: int, attempts: int) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "RuleForge/0.1"})
    last_error: BaseException | None = None
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                status = getattr(response, "status", 200)
                if status != 200:
                    raise FetchError(f"{source_id}: HTTP {status}")
                raw = response.read(max_bytes + 1)
            if len(raw) > max_bytes:
                raise FetchError(f"{source_id}: response exceeds {max_bytes} bytes")
            return raw
        except urllib.error.HTTPError as exc:
            if 400 <= exc.code < 500:
                raise FetchError(f"{source_id}: HTTP {exc.code}") from exc
            last_error = exc
        except FetchError:
            raise
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = exc
        if attempt + 1 < attempts:
            time.sleep(2**attempt)
    raise FetchError(f"{source_id}: {last_error}") from last_error


def fetch_source(
    source: Source,
    cache_dir: str | Path,
    *,
    target: str = "",
    timeout: float = 30.0,
    offline: bool = False,
    refresh: bool = False,
    max_bytes: int = 25 * 1024 * 1024,
    attempts: int = 3,
    metadata_cache: dict[str, bytes] | None = None,
) -> FetchedResource:
    if source.local_path:
        try:
            with Path(source.local_path).open("rb") as stream:
                raw = stream.read(max_bytes + 1)
            if len(raw) > max_bytes:
                raise FetchError(f"{source.id}: local list exceeds {max_bytes} bytes")
            # Existing Windows checkouts can still have CRLF after the repository switches to LF.
            raw = raw.replace(b"\r\n", b"\n")
            content = raw.decode("utf-8-sig")
        except (OSError, UnicodeError) as exc:
            raise FetchError(f"{source.id}: cannot read local rule list: {exc}") from exc
        if not any(line.strip() and not line.lstrip().startswith("#") for line in content.splitlines()):
            raise FetchError(f"{source.id}: local rule list is empty")
        return FetchedResource(source, content, hashlib.sha256(raw).hexdigest(), False)
    if source.url.startswith("inline:"):
        raw = source.url.removeprefix("inline:").encode("utf-8")
        return FetchedResource(
            source,
            raw.decode("utf-8"),
            hashlib.sha256(raw).hexdigest(),
            True,
        )
    if target not in {"", "quantumult-x", "mihomo"}:
        raise ValueError(f"unsupported cache target: {target}")
    cache_root = Path(cache_dir)
    cache_path = _cache_path(cache_root / target, source.url)
    read_path = cache_path
    if target and not refresh and not read_path.exists():
        read_path = _cache_path(cache_root, source.url)  # Shared cache from earlier releases.
    if not refresh and read_path.exists():
        raw = read_path.read_bytes()
        sha256 = hashlib.sha256(raw).hexdigest()
        resolved_url = ""
        if source.resolver:
            metadata_path = read_path.with_suffix(f".{sha256}.json")
            if not metadata_path.exists():
                metadata_path = read_path.with_suffix(".json")  # Legacy sidecar.
            try:
                metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
                if metadata.get("sha256") == sha256:
                    resolved_url = metadata.get("resolved_url", "")
            except (FileNotFoundError, ValueError, AttributeError):
                pass
        return FetchedResource(source, _decode_rules(raw, source.id), sha256, True, resolved_url)
    if offline:
        raise FetchError(f"offline cache miss: {source.id}")
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    resolved_url = source.url
    if source.resolver == "magicrule":
        index_url = source.url.split("#", 1)[0]

        def download_magicrule(url: str) -> bytes:
            if url == index_url:
                stage = "client index"
            elif "/data/rules/" in url:
                stage = "category manifest"
            else:
                stage = "rule artifact"
            try:
                return _download(url, source.id, timeout, max_bytes, attempts)
            except FetchError as exc:
                raise FetchError(f"{exc} [MagicRule {stage}]") from exc

        try:
            raw, resolved_url = resolve_resource(
                source, download_magicrule,
                metadata_cache if metadata_cache is not None else {},
            )
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            raise FetchError(f"{source.id}: {exc}") from exc
    else:
        raw = _download(source.url, source.id, timeout, max_bytes, attempts)
    sha256 = hashlib.sha256(raw).hexdigest()
    resource = FetchedResource(source, _decode_rules(raw, source.id), sha256, False, resolved_url)
    if resource.parsed.issues or not resource.parsed.rules:
        return resource  # Let the build report line-level diagnostics, keeping the previous cache.
    if target == "mihomo" and resource.unsupported_mihomo_rules:
        return resource
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    if source.resolver:
        # A reader of the old body can still resolve its metadata until the new body is committed.
        metadata = json.dumps({"resolved_url": resolved_url, "sha256": sha256}).encode("utf-8")
        _replace_cache_file(cache_path.with_suffix(f".{sha256}.json"), metadata)
    _replace_cache_file(cache_path, raw)
    return resource
