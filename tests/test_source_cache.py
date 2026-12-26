from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ruleforge.cli import main
from ruleforge.fetch import FetchError, fetch_source
from ruleforge.model import Source
from ruleforge.parsers import parse_resource


class SourceCacheTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.cache = self.root / "cache"
        self.url = "https://example.test/rules.list"
        self.source = Source("sample", "filter", "surge", "demo", "direct", self.url, "surge")
        self.manifest = self.root / "sources.yaml"
        self.manifest.write_text(
            "schema_version: 1\ntarget: quantumult-x\nsources:\n"
            "  - id: sample\n    kind: filter\n    format: surge\n    category: demo\n"
            f"    policy: direct\n    url: {self.url}\n    parser: surge\n    enabled: true\n",
            encoding="utf-8",
        )

    def build(self, mode, *, manifest=None, output="out", stderr=None):
        with redirect_stdout(io.StringIO()), redirect_stderr(stderr or io.StringIO()):
            return main(["build", mode, "--fail-on-conflict", "--manifest", str(manifest or self.manifest),
                         "--cache-dir", str(self.cache), "--output-dir", str(self.root / output),
                         "--diagnostics-dir", str(self.root / "diagnostics")])

    def test_failed_refresh_preserves_cache_output_and_diagnostics(self):
        good = b"\xef\xbb\xbfDOMAIN,valid.test\r\n"
        with patch("ruleforge.fetch._download", return_value=good):
            self.assertEqual(self.build("--refresh"), 0)
        cached = next((self.cache / "quantumult-x").glob("*.txt"))
        safe = self.root / "out/categories/safe/demo.list"
        for body, error_field in (
            (b"# comments only", "parse_issues"),
            (b"<html>unavailable</html>", "parse_issues"),
            (b"DOMAIN,valid.test\nIP-CIDR,10.0.0.1/44", "parse_issues"),
            (b"DOMAIN,bad\xffname.test", "fetch_errors"),
        ):
            with self.subTest(body=body):
                previous_output = safe.read_bytes()
                with patch("ruleforge.fetch._download", return_value=body):
                    self.assertEqual(self.build("--refresh"), 1)
                diagnosis = json.loads((self.root / "diagnostics/build-failure.json").read_text("utf-8"))
                self.assertTrue(diagnosis[error_field])
                self.assertEqual(cached.read_bytes(), good)
                self.assertEqual(safe.read_bytes(), previous_output)
                with patch("ruleforge.fetch._download", side_effect=AssertionError("offline")):
                    self.assertEqual(self.build("--offline"), 0)

    def test_domain_sets_reject_error_pages_without_poisoning_good_cache(self):
        source = replace(self.source, format="domain-set", parser="domain-set")
        good = b"# rules\n+.youtube\n.example.org\nAPI.Example.org.\n*.cdn.example.org\n"
        for client in ("quantumult-x", "mihomo"):
            with patch("ruleforge.fetch._download", return_value=good):
                valid = fetch_source(source, self.cache, target=client, refresh=True)
                self.assertFalse(valid.parsed.issues)
                self.assertEqual(len(valid.parsed.rules), 4)
            for invalid in (b"<html>\n503\nUnavailable\n", b"404", b"NotFound", b"**",
                            b"*.com", b"bad..example", b".-bad.example", b"192.0.2.1",
                            b"+.bad*.example", b"foo.example..", b"example.org\n<html>",
                            b"z" * 64 + b".example"):
                with self.subTest(client=client, invalid=invalid):
                    with patch("ruleforge.fetch._download", return_value=invalid):
                        self.assertTrue(fetch_source(source, self.cache, target=client, refresh=True).parsed.issues)
                    cached = fetch_source(source, self.cache, target=client, offline=True)
                    self.assertEqual(cached.sha256, valid.sha256)

    def test_offline_rejects_invalid_utf8_from_legacy_cache(self):
        with patch("ruleforge.fetch._download", return_value=b"DOMAIN,valid.test"):
            fetch_source(self.source, self.cache, refresh=True)
        next(self.cache.glob("*.txt")).write_bytes(b"DOMAIN,bad\xff.test")
        with self.assertRaisesRegex(FetchError, "sample: invalid UTF-8"):
            fetch_source(self.source, self.cache, offline=True)

    def test_interrupted_replacement_keeps_previous_bytes(self):
        with patch("ruleforge.fetch._download", return_value=b"DOMAIN,old.test"):
            fetch_source(self.source, self.cache, refresh=True)
        original_files = list(self.cache.iterdir())
        with patch("ruleforge.fetch._download", return_value=b"DOMAIN,new.test"), \
                patch.object(Path, "replace", side_effect=OSError("replace failed")):
            with self.assertRaisesRegex(OSError, "replace failed"):
                fetch_source(self.source, self.cache, refresh=True)
        self.assertEqual(list(self.cache.iterdir()), original_files)
        self.assertEqual(fetch_source(self.source, self.cache, offline=True).text, "DOMAIN,old.test")

    def test_legacy_resolver_sidecar_and_interrupted_refresh(self):
        source = replace(self.source, resolver="magicrule")
        old_body = b"DOMAIN,old.test"
        old_digest = hashlib.sha256(old_body).hexdigest()
        key = hashlib.sha256(source.url.encode()).hexdigest()[:24]
        self.cache.mkdir()
        body = self.cache / f"{key}.txt"
        body.write_bytes(old_body)
        body.with_suffix(".json").write_text(json.dumps({"resolved_url": "old-url", "sha256": old_digest}))
        original_replace = Path.replace

        def interrupt_body_write(temporary, target):
            if target == body:
                raise OSError("interrupted body write")
            return original_replace(temporary, target)

        with patch("ruleforge.fetch.resolve_resource", return_value=(b"DOMAIN,new.test", "new-url")), \
                patch.object(Path, "replace", interrupt_body_write):
            with self.assertRaisesRegex(OSError, "interrupted body write"):
                fetch_source(source, self.cache, refresh=True)
        previous = fetch_source(source, self.cache, offline=True)
        self.assertEqual((previous.sha256, previous.resolved_url), (old_digest, "old-url"))
        targeted = fetch_source(source, self.cache, target="mihomo", offline=True)
        self.assertEqual((targeted.sha256, targeted.resolved_url), (old_digest, "old-url"))
        self.assertFalse((self.cache / "mihomo").exists())

    def test_shared_url_keeps_last_compatible_body_for_each_client(self):
        mihomo = self.root / "mihomo.yaml"
        mihomo.write_text(self.manifest.read_text("utf-8").replace("target: quantumult-x", "target: mihomo"),
                          encoding="utf-8")
        with patch("ruleforge.fetch._download", return_value=b"DOMAIN,old.test"):
            self.assertEqual(self.build("--refresh", manifest=mihomo, output="mihomo"), 0)
        with patch("ruleforge.fetch._download", return_value=b"USER-AGENT,Client*"):
            self.assertEqual(self.build("--refresh"), 0)
            errors = io.StringIO()
            self.assertEqual(self.build("--refresh", manifest=mihomo, output="mihomo", stderr=errors), 3)
        self.assertIn("unsupported Mihomo rules=1 sample=sample:1:USER-AGENT", errors.getvalue())
        with patch("ruleforge.fetch._download", side_effect=AssertionError("offline")):
            self.assertEqual(self.build("--offline"), 0)
            self.assertEqual(self.build("--offline", manifest=mihomo, output="mihomo"), 0)
        self.assertIn("user-agent,Client*,direct", (self.root / "out/categories/safe/demo.list").read_text("utf-8"))
        self.assertIn("DOMAIN,old.test", (self.root / "mihomo/categories/safe/demo.list").read_text("utf-8"))

    def test_local_file_hash_uses_repository_lf_even_for_existing_windows_checkouts(self):
        body = b"# comment\nDOMAIN,local.test\n"
        path = self.root / "local.list"
        source = replace(self.source, url="local:local.list", local_path=str(path))
        for working_bytes in (body, body.replace(b"\n", b"\r\n")):
            path.write_bytes(working_bytes)
            result = fetch_source(source, self.cache, offline=True)
            self.assertEqual(result.sha256, hashlib.sha256(body).hexdigest())
            self.assertEqual(result.text, body.decode())

    def test_cidr_requires_valid_address_prefix_and_declared_family(self):
        rows = ["IP-CIDR,0.0.0.0/0", "IP-CIDR,192.0.2.1/32", "IP-CIDR,192.0.2.1/24",
                "IP-CIDR6,::/0", "IP6-CIDR,2001:db8::1/128", "IP-CIDR,2001:db8::/64",
                "IP-CIDR6,192.0.2.1/32", "IP-CIDR,256.1.2.3/32", "IP-CIDR6,::/129",
                "IP-CIDR,192.0.2.1", "IP-CIDR,192.0.2.0/255.255.255.0"]
        parsed = parse_resource("\n".join(rows), self.source)
        self.assertEqual([rule.raw for rule in parsed.rules], rows[:5])
        self.assertEqual([issue.line_number for issue in parsed.issues], list(range(6, len(rows) + 1)))


if __name__ == "__main__":
    unittest.main()
