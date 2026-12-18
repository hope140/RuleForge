"""Opt in with RULEFORGE_MIHOMO_BIN. RULEFORGE_GEODATA_DIR may contain ASN.mmdb."""

import json
import os
from pathlib import Path
import shutil
import socket
from socketserver import BaseRequestHandler, UDPServer
import struct
import subprocess
import tempfile
from threading import Thread
import time
import unittest


ROOT = Path(__file__).resolve().parents[1]
AI_PROVIDER = ROOT / "outputs/mihomo/categories/safe/ai.list"
HOST = "routing-probe.ruleforge.test"
LOCAL = "127.0.0.1"
KERNEL = os.environ.get("RULEFORGE_MIHOMO_BIN")


class ProbeDNS(BaseRequestHandler):
    def handle(self) -> None:
        packet, udp = self.request
        # The controlled client sends a single uncompressed question. Drop
        # its optional extra records and reply with loopback for A queries.
        pos = 12
        labels = []
        while packet[pos]:
            size = packet[pos]
            labels.append(packet[pos + 1:pos + 1 + size].decode("ascii").lower())
            pos += size + 1
        qtype = struct.unpack_from("!H", packet, pos + 1)[0]
        self.server.names.append(".".join(labels))
        answer = b""
        if qtype == 1:
            answer = struct.pack("!HHHIH4s", 0xC00C, 1, 1, 0, 4, socket.inet_aton(LOCAL))
        header = packet[:2] + struct.pack("!5H", 0x8180, 1, int(bool(answer)), 0, 0)
        udp.sendto(header + packet[12:pos + 5] + answer, self.client_address)


def probe(provider: str) -> list[str]:
    with tempfile.TemporaryDirectory() as temp, UDPServer((LOCAL, 0), ProbeDNS) as dns, socket.socket() as backend:
        home = Path(temp)
        (home / "ai.list").write_text(provider, encoding="utf-8")
        geodata = os.environ.get("RULEFORGE_GEODATA_DIR")
        asn = Path(geodata) / "ASN.mmdb" if geodata else None
        if asn is not None and asn.is_file() and asn.stat().st_size:
            shutil.copyfile(asn, home / "ASN.mmdb")
        elif any(line.startswith("IP-ASN,") for line in provider.splitlines()):
            raise RuntimeError("AI provider needs ASN.mmdb; set RULEFORGE_GEODATA_DIR to its directory")
        backend.bind((LOCAL, 0))
        backend.listen()
        backend.settimeout(5)
        with socket.socket() as reservation:
            reservation.bind((LOCAL, 0))
            port = reservation.getsockname()[1]
        backend_port = backend.getsockname()[1]
        dns_url = f"udp://{LOCAL}:{dns.server_address[1]}"
        # Even unexpected geodata downloads can only reach our mock backend.
        config = {
            "port": port, "allow-lan": False, "mode": "rule", "ipv6": False,
            "find-process-mode": "off", "geo-auto-update": False,
            "geox-url": {key: f"http://{LOCAL}:{backend_port}/disabled"
                         for key in ("asn", "mmdb", "geoip", "geosite")},
            "dns": {"enable": True, "enhanced-mode": "redir-host", "ipv6": False,
                    "nameserver": [dns_url], "default-nameserver": [dns_url]},
            "proxies": [{"name": "after-ai", "type": "http", "server": LOCAL, "port": backend_port}],
            "rule-providers": {"ai": {"type": "file", "behavior": "classical", "format": "text", "path": "./ai.list"}},
            "rules": ["RULE-SET,ai,REJECT", f"DOMAIN,{HOST},after-ai", "MATCH,REJECT"],
        }
        config_file = home / "config.yaml"
        config_file.write_text(json.dumps(config), encoding="utf-8")
        dns.names = []
        responder = Thread(target=dns.serve_forever, args=(0.05,), daemon=True)
        with (home / "kernel.log").open("w+b") as log:
            process = subprocess.Popen([KERNEL, "-d", str(home), "-f", str(config_file)], stdout=log,
                                       stderr=subprocess.STDOUT, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            responder.start()
            try:
                deadline = time.monotonic() + 8
                while process.poll() is None and time.monotonic() < deadline:
                    try:
                        client = socket.create_connection((LOCAL, port), timeout=0.2)
                        break
                    except OSError:
                        time.sleep(0.05)
                else:
                    raise RuntimeError("Mihomo did not open its HTTP proxy")
                with client:
                    client.sendall(f"CONNECT {HOST}:443 HTTP/1.1\r\nHost: {HOST}:443\r\n\r\nx".encode())
                    connection, _ = backend.accept()
                    with connection:
                        connection.settimeout(3)
                        with connection.makefile("rb") as request:
                            first_line = request.readline(1024)
                        if first_line.split()[:2] != [b"CONNECT", f"{HOST}:443".encode()]:
                            raise AssertionError(f"Unexpected fallback request: {first_line!r}")
                return list(dns.names)
            except (OSError, RuntimeError, AssertionError) as exc:
                log.seek(0)
                raise AssertionError(f"{exc}\n{log.read().decode(errors='replace')}") from exc
            finally:
                process.terminate()
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=3)
                dns.shutdown()
                responder.join(timeout=1)


@unittest.skipUnless(KERNEL, "set RULEFORGE_MIHOMO_BIN to run the local Mihomo DNS regression")
class MihomoDNSRuntimeTests(unittest.TestCase):
    def test_ai_provider_skips_dns_before_later_domain_match(self) -> None:
        provider = AI_PROVIDER.read_text(encoding="utf-8")
        restricted = "IP-CIDR,24.199.123.28/32,no-resolve"
        self.assertNotIn(HOST, probe(provider), "published AI provider triggered destination DNS")
        self.assertIn(restricted, provider.splitlines())
        control = provider.replace(restricted + "\n", restricted.removesuffix(",no-resolve") + "\n", 1)
        self.assertIn(HOST, probe(control), "control did not observe the destination DNS lookup")
