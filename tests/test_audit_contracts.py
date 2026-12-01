from __future__ import annotations

import itertools
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ruleforge.audit import audit_rules
from ruleforge.cli import main
from ruleforge.model import Rule


class AuditContractTests(unittest.TestCase):
    def test_mihomo_merges_no_resolve_only_within_the_same_selector_and_policy(self) -> None:
        for kind, network in (("IP-CIDR", "192.0.2.0/24"), ("IP6-CIDR", "2001:db8::/32")):
            plain = Rule("first", "surge", "social", "Proxy", kind, network)
            restricted = replace(plain, source_id="other", category="proxy", options=("no-resolve",))
            rejected = replace(plain, category="reject", policy="reject")
            source_ip = replace(plain, options=("src",))
            for copies in itertools.permutations((plain, restricted)):
                result = audit_rules((*copies, rejected, source_ip), target="mihomo")
                retained, reject, src = result.kept_rules
                self.assertEqual(retained.category, copies[0].category)
                self.assertEqual(retained.source_id, copies[0].source_id)
                self.assertEqual(retained.options, ("no-resolve",))
                self.assertEqual(reject.options, ())
                self.assertEqual(src.options, ("src",))
                self.assertEqual(result.duplicates[0].kept, retained)
                conflicts = [c for c in result.conflicts if c.kind == "exact-policy"]
                self.assertEqual(len(conflicts), 1)
                self.assertEqual((conflicts[0].left, conflicts[0].right), (retained, rejected))
            self.assertEqual(audit_rules([plain], target="mihomo").kept_rules, (plain,))
            self.assertEqual(audit_rules([plain, restricted], target="quantumult-x").kept_rules, (plain,))

    def test_strict_build_rejects_cyclic_exact_selector_and_preserves_output(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "output"
            output.mkdir()
            marker = output / "build.json"
            marker.write_bytes(b"previous build")
            manifest = root / "manifest.yaml"
            lines = ["schema_version: 1", "target: mihomo", "sources:"]
            for category in ("ai", "google", "proxy"):
                lines.extend((
                    f"  - id: {category}", "    kind: inline", "    format: clash",
                    f"    category: {category}", f"    policy: {category}", "    parser: inline",
                    f"    url: inline:DOMAIN,apple-relay.cloudflare.com,{category}", "    enabled: true",
                ))
            manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
            status = main(["build", "--manifest", str(manifest), "--output-dir", str(output),
                           "--offline", "--fail-on-conflict"])
            self.assertEqual(status, 2)
            self.assertEqual(marker.read_bytes(), b"previous build")

    def test_nested_suffix_lookup_preserves_all_pairs_and_report_order(self) -> None:
        names = ("zone.test", "abc.zone.test", "z.zone.test", "test", "zone-test", "notatest")
        rules = [Rule(name, "clash", name, name, "HOST-SUFFIX", name) for name in names]
        expected = [(a, b) for a, b in itertools.combinations(sorted(names), 2)
                    if a.endswith("." + b) or b.endswith("." + a)]
        result = audit_rules(reversed(rules))
        self.assertEqual([(c.left.value, c.right.value) for c in result.conflicts], expected)
