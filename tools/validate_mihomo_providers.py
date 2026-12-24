"""Load the generated provider and routing fragments with a real Mihomo kernel."""
from __future__ import annotations

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import secrets
import shutil
import socket
import subprocess
import tempfile
import threading
import time
from urllib.error import URLError
from urllib.request import ProxyHandler, Request, build_opener


PUBLIC_BASE = "https://raw.githubusercontent.com/hope140/RuleForge/main/outputs/mihomo/"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class ProviderServer(ThreadingHTTPServer):
    # The kernel initializes all providers concurrently.
    request_queue_size = 64


def validate(binary: Path, geodata: Path, output: Path) -> None:
    build_data = json.loads((output / "build.json").read_text(encoding="utf-8"))
    categories = build_data["safe_categories"]
    priority_providers = build_data.get("priority_providers", [])
    all_entries = [*priority_providers, *categories]
    expected = {item["category"]: item["rule_count"] for item in all_entries}
    expected_relpaths = {}
    for item in priority_providers:
        expected_relpaths[item["category"]] = f"priority/{item['filename']}"
    for item in categories:
        expected_relpaths[item["category"]] = f"categories/safe/{item['filename']}"

    providers = (output / "rule-providers.safe.yaml").read_text(encoding="utf-8")
    routes = (output / "rules.safe.yaml").read_text(encoding="utf-8")
    # Read the renderer's named provider blocks before substituting the local server.
    blocks = re.findall(r"^  ([\w-]+):\n((?:    [^\n]+\n)+)", providers, re.MULTILINE)
    if sorted(name for name, block in blocks) != sorted(expected):
        raise ValueError("generated provider names differ from the build summary")
    for name, block in blocks:
        urls = re.findall(r'^    url: "([^"]+)"$', block, re.MULTILINE)
        if urls != [PUBLIC_BASE + expected_relpaths[name]]:
            raise ValueError(f"{name}: provider URL differs from its published file")

    groups = {item["policy"] for item in all_entries} - {"direct", "reject", "DIRECT", "REJECT"}
    if "proxy" in groups:
        groups.remove("proxy")
        groups.add("全球加速")
    policies = [{"name": name, "type": "select", "proxies": ["DIRECT"]} for name in sorted(groups)]
    with tempfile.TemporaryDirectory(prefix="ruleforge-kernel-") as temp:
        home = Path(temp)
        # A fresh provider cache forces the kernel to read the candidate files.
        for name in ("geosite.dat", "geoip.dat", "Country.mmdb", "geoip.metadb", "ASN.mmdb"):
            if (geodata / name).is_file():
                shutil.copyfile(geodata / name, home / name)
        handler = partial(QuietHandler, directory=str(output))
        with ProviderServer(("127.0.0.1", 0), handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                local_files = f"http://127.0.0.1:{server.server_port}/"
                with socket.socket() as sock:
                    sock.bind(("127.0.0.1", 0))
                    port = sock.getsockname()[1]
                token = secrets.token_hex(24)
                config = home / "assembled.yaml"
                config.write_text(
                    f"log-level: warning\nexternal-controller: 127.0.0.1:{port}\nsecret: {json.dumps(token)}\n"
                    f"proxy-groups: {json.dumps(policies, ensure_ascii=False)}\n"
                    + providers.replace(PUBLIC_BASE, local_files) + "\n" + routes,
                    encoding="utf-8",
                )
                cmd = [str(binary), "-d", str(home), "-f", str(config)]
                subprocess.run([*cmd, "-t"], check=True)
                with subprocess.Popen(cmd) as kernel:
                    try:
                        check_loaded(kernel, port, token, expected, home, output, expected_relpaths=expected_relpaths)
                    finally:
                        if kernel.poll() is None:
                            kernel.terminate()
                            try:
                                kernel.wait(timeout=5)
                            except subprocess.TimeoutExpired:
                                kernel.kill()
            finally:
                server.shutdown()
                thread.join()
    print(f"Mihomo loaded {len(expected)} classical providers and {sum(expected.values())} rules")


def check_loaded(kernel: subprocess.Popen, port: int, token: str, expected: dict[str, int],
                 home: Path, safe: Path, *, expected_relpaths: dict[str, str] | None = None) -> None:
    opener = build_opener(ProxyHandler({}))
    request = Request(f"http://127.0.0.1:{port}/providers/rules",
                      headers={"Authorization": f"Bearer {token}"})
    deadline = time.monotonic() + 30
    observed = {}
    while time.monotonic() < deadline:
        if kernel.poll() is not None:
            raise RuntimeError(f"Mihomo exited during provider initialization ({kernel.returncode})")
        try:
            with opener.open(request, timeout=2) as response:
                entries = json.load(response)["providers"]
            if entries is None:
                # The controller can answer before its rule providers are registered.
                time.sleep(0.2)
                continue
            if not isinstance(entries, dict):
                raise ValueError("Mihomo returned an invalid rule provider map")
            observed = {name: item["ruleCount"] for name, item in entries.items()}
            if observed == expected and all((home / "rule_providers" / (n + ".list")).is_file() for n in expected):
                for name in expected:
                    cached = home / "rule_providers" / (name + ".list")
                    source_file = safe / (expected_relpaths[name] if expected_relpaths else f"{name}.list")
                    if cached.read_bytes() != source_file.read_bytes():
                        raise ValueError(f"{name}: cached bytes differ from the candidate provider")
                return
        except (URLError, TimeoutError):
            pass  # The controller may start after the process is running.
        time.sleep(0.2)
    differences = {name: (expected.get(name), observed.get(name))
                   for name in expected.keys() | observed.keys() if expected.get(name) != observed.get(name)}
    missing = [name for name in expected if not (home / "rule_providers" / (name + ".list")).is_file()]
    raise RuntimeError(f"provider initialization incomplete; expected/loaded: {differences}; missing files: {missing}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kernel", required=True, type=Path)
    parser.add_argument("--geodata-dir", required=True, type=Path)
    parser.add_argument("--output", type=Path, default=Path("outputs/mihomo"))
    args = parser.parse_args()
    validate(args.kernel.resolve(), args.geodata_dir, args.output.resolve())
