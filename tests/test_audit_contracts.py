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

    def test_ip_asn_and_geoip_deduplicate_no_resolve_and_emit_no_resolve(self) -> None:
        for kind, value, mihomo_line, qx_line in (
            ("IP-ASN", "211157", "IP-ASN,211157,no-resolve", "ip-asn,211157,电报代理,no-resolve"),
            ("GEOIP", "GOOGLE", "GEOIP,GOOGLE,no-resolve", "geoip,GOOGLE,电报代理,no-resolve"),
        ):
            plain = Rule("first", "clash", "telegram", "电报代理", kind, value)
            restricted = replace(plain, source_id="other", options=("no-resolve",))
            result = audit_rules((plain, restricted), target="mihomo")
            self.assertEqual(len(result.kept_rules), 1)
            self.assertEqual(result.kept_rules[0].to_mihomo(), mihomo_line)
            self.assertEqual(plain.to_mihomo(), mihomo_line)
            self.assertEqual(plain.to_quantumultx(), qx_line)
        src_rule = Rule("first", "clash", "proxy", "全球加速", "IP-CIDR", "192.0.2.0/24", ("src",))
        self.assertEqual(src_rule.to_mihomo(), "IP-CIDR,192.0.2.0/24,src")

    def test_cidr_parser_canonicalizes_non_zero_host_bits(self) -> None:
        from ruleforge.model import Source
        from ruleforge.parsers import parse_resource

        source = Source("test", "filter", "clash", "social", "全球加速", "https://example.test", "clash-classical")
        parsed = parse_resource("IP-CIDR,203.74.95.130/28\nIP-CIDR,104.244.42.0/21\n", source)
        self.assertEqual(parsed.issues, ())
        self.assertEqual([r.value for r in parsed.rules], ["203.74.95.128/28", "104.244.40.0/21"])

    def test_curation_blocks_broad_cloud_cidrs_local_ms_domains_wide_uas_and_moves_geoip_netflix(self) -> None:
        from ruleforge.curation import curate_rules

        rules = (
            Rule("ali", "clash", "china-services", "direct", "IP-CIDR", "8.128.0.0/10"),
            Rule("ali", "clash", "china-services", "direct", "IP-CIDR", "47.80.0.0/12"),
            Rule("wa", "clash", "social", "全球加速", "IP-CIDR", "34.224.0.0/12"),
            Rule("nf", "clash", "netflix", "Netflix", "IP-CIDR", "54.0.0.0/16"),
            Rule("ms", "clash", "microsoft", "微软服务", "HOST-SUFFIX", "mshome.net"),
            Rule("ms", "clash", "microsoft", "微软服务", "HOST-SUFFIX", "msftncsi.com"),
            Rule("ms", "quantumult-x", "microsoft", "微软服务", "USER-AGENT", "Microsoft*"),
            Rule("nf", "quantumult-x", "netflix", "Netflix", "USER-AGENT", "Argo*"),
            Rule("gm", "surge", "global-media", "国际媒体", "GEOIP", "NETFLIX"),
            Rule("gg", "quantumult-x", "google", "谷歌服务", "HOST", "mtalk.google.com"),
        )
        curated = curate_rules(rules)
        self.assertEqual(len(curated.dropped), 8)
        moved = {(r.rule_type, r.value): (r.category, r.policy) for r in curated.rules}
        self.assertEqual(moved[("GEOIP", "NETFLIX")], ("netflix", "Netflix"))
        self.assertEqual(moved[("HOST", "mtalk.google.com")], ("china-direct", "direct"))

    def test_priority_overrides_omit_dead_rules_against_fixed_security_prefix(self) -> None:
        from ruleforge.audit import resolve_conflicts

        direct_exc = Rule("direct", "clash", "direct-exception", "direct", "HOST-SUFFIX", "example.test")
        biz_host = Rule("google", "clash", "google", "谷歌服务", "HOST", "example.test")
        resolution = resolve_conflicts(audit_rules((direct_exc, biz_host)))
        self.assertEqual(resolution.priority_override_rules, ())

    def test_curation_cleans_shared_cdn_roots_and_reclassifies_apple_ai_hosts(self) -> None:
        from ruleforge.curation import curate_rules

        rules = (
            Rule("ms", "clash", "microsoft", "微软服务", "HOST-SUFFIX", "edgesuite.net"),
            Rule("ms", "clash", "microsoft", "微软服务", "HOST-SUFFIX", "here.com"),
            Rule("gm", "clash", "global-media", "国际媒体", "HOST-SUFFIX", "s3-ap-southeast-1.amazonaws.com"),
            Rule("ai", "clash", "ai", "AI", "HOST", "apple-relay.apple.com"),
            Rule("ai", "clash", "ai", "AI", "HOST", "guzzoni.apple.com"),
            Rule("ai", "clash", "ai", "AI", "HOST-SUFFIX", "apps.mzstatic.com"),
            Rule("ai", "clash", "ai", "AI", "HOST-SUFFIX", "smoot.apple.com"),
        )
        curated = curate_rules(rules)
        self.assertEqual(len(curated.dropped), 3)
        self.assertEqual(len(curated.rules), 4)
        self.assertTrue(all(r.category == "apple" and r.policy == "苹果服务" for r in curated.rules))

    def test_same_category_host_subsumed_by_host_suffix_is_deduplicated(self) -> None:
        from ruleforge.audit import resolve_conflicts

        host = Rule("gg", "clash", "google", "谷歌服务", "HOST", "redirector.gvt1.com")
        suffix = Rule("gg", "clash", "google", "谷歌服务", "HOST-SUFFIX", "redirector.gvt1.com")
        broad = Rule("yt", "clash", "youtube", "YouTube", "HOST-SUFFIX", "gvt1.com")
        resolution = resolve_conflicts(audit_rules((host, suffix, broad)))
        self.assertNotIn(host, resolution.rules)
        self.assertIn(suffix, resolution.rules)
        self.assertEqual(resolution.priority_override_rules, (suffix,))

    def test_plan_mihomo_priority_providers_groups_acyclic_and_falls_back_on_cycle(self) -> None:
        from ruleforge.audit import RoutingConstraint
        from ruleforge.render import plan_mihomo_priority_providers

        r_direct = Rule("d", "clash", "china-direct", "direct", "HOST", "a.example.test")
        r_google = Rule("g", "clash", "google", "谷歌服务", "HOST-SUFFIX", "b.example.test")
        providers, inline = plan_mihomo_priority_providers((r_direct, r_google))
        self.assertEqual(inline, ())
        self.assertEqual([(slug, pol) for slug, pol, _ in providers], [
            ("priority-direct", "DIRECT"),
            ("priority-google", "谷歌服务"),
        ])

        r_direct_2 = Rule("d", "clash", "china-direct", "direct", "HOST-SUFFIX", "c.example.test")
        cycle = (
            RoutingConstraint(r_direct, r_google, "a before b"),
            RoutingConstraint(r_google, r_direct_2, "b before c"),
        )
        providers_cycle, inline_cycle = plan_mihomo_priority_providers(
            (r_direct, r_google, r_direct_2),
            constraints=cycle,
        )
        self.assertEqual(providers_cycle, [])
        self.assertEqual(inline_cycle, (r_direct, r_google, r_direct_2))

    def test_mixed_priority_policies_keep_original_order_and_optional_timestamp(self) -> None:
        from ruleforge.audit import RoutingConstraint
        from ruleforge.render import render_mihomo_priority_providers
        specific = Rule("local", "clash", "custom", "单独策略", "HOST", "api.example.test")
        broad = Rule("google", "clash", "google", "谷歌服务", "HOST-SUFFIX", "example.test")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            providers, inline = render_mihomo_priority_providers((broad,), root)
            self.assertEqual(inline, ())
            self.assertEqual(providers[0]["rule_count"], 1)
            self.assertIn(broad.to_mihomo(), (root / "priority-google.list").read_text(encoding="utf-8"))
            providers, inline = render_mihomo_priority_providers(
                (specific, broad), root, constraints=(RoutingConstraint(specific, broad, "specific first"),),
            )
            self.assertEqual(providers, [])
            self.assertEqual(inline, (specific, broad))
            self.assertEqual(list(root.glob("*.list")), [])

    def test_apple_preview_distinguishes_domestic_and_global_policies(self) -> None:
        from ruleforge.audit import resolve_conflicts
        from ruleforge.preview import build_priority_preview
        for wrong, expected in (
            (Rule("cn", "clash", "apple-cn", "苹果直连", "HOST", "guzzoni.apple.com"), "苹果服务"),
            (Rule("global", "clash", "apple", "苹果服务", "HOST-SUFFIX", "icloud.com.cn"), "苹果直连"),
        ):
            for target in ("mihomo", "quantumult-x"):
                with self.subTest(host=wrong.value, target=target):
                    preview = build_priority_preview(resolve_conflicts(audit_rules([wrong])), target=target)
                    self.assertEqual(preview.apple_contract_gap_count, 1)
                    self.assertEqual(preview.candidate_rules[0].policy, expected)
                    self.assertEqual(preview.items[0].actual_rule, wrong)

    def test_tencent_update_exception_is_limited_to_reviewed_source_and_hosts(self) -> None:
        from ruleforge.curation import curate_rules
        entry = Rule("awavenue-ads", "clash", "reject", "reject", "HOST", "p2pupdate.gamedl.qq.com")
        other_source = replace(entry, source_id="independent-list")
        sibling = replace(entry, value="other.gamedl.qq.com")
        result = curate_rules([entry, other_source, sibling])
        self.assertEqual(result.rules, (other_source, sibling))
        self.assertEqual(result.dropped[0].reason, "tencent-game-update-exception")
