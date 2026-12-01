from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ruleforge.audit import ResolutionResult, RoutingConstraint, audit_rules, resolve_conflicts
from ruleforge.curation import curate_rules
from ruleforge.model import Rule
from ruleforge.preview import build_priority_preview
from ruleforge.routing import order_rules_for_category_providers
from ruleforge.runtime import RouteProbe, simulate_route


class ReviewedRouteTests(unittest.TestCase):
    def test_optimizely_shared_scripts_keep_the_general_route(self):
        for target in ("quantumult-x", "mihomo"):
            with self.subTest(target=target):
                host = "cdn.optimizely.com"
                generic = Rule("general", target, "microsoft", "全球加速", "HOST-SUFFIX", "optimizely.com")
                media = Rule("disney", target, "global-media", "国际媒体", "HOST", "service.example")
                shared = [Rule("disney", target, "global-media", "国际媒体", kind, host)
                          for kind in ("HOST", "HOST-SUFFIX")]
                curated = curate_rules([generic, media, *shared])
                self.assertEqual(set(curated.rules), {generic, media})
                ordered = order_rules_for_category_providers(curated.rules)
                self.assertEqual(simulate_route(ordered, RouteProbe(domain=host)).rule, generic)

    def test_google_china_rewrite_matches_whole_host(self):
        profile = (ROOT / "profiles/quantumult-x/config.example.conf").read_text(encoding="utf-8")
        pattern, = re.findall(r"^(\S+) url 302 https://www\.google\.com$", profile, re.MULTILINE)
        for url in ("http://g.cn", "https://www.google.cn/search", "HTTPS://GOOGLE.CN:8443/a",
                    "http://www.g.cn?x=1", "https://google.cn#fragment"):
            with self.subTest(url=url):
                self.assertRegex(url, pattern)
        for url in ("http://google.cnn.com/", "http://wwwagoogle.cn/", "http://g.cn.example/",
                    "http://g.cn@example.org/", "http://g.cn:80.example.org/"):
            with self.subTest(url=url):
                self.assertNotRegex(url, pattern)

    def test_preview_candidates_must_change_their_witness_after_placement(self):
        hostname = "googletraveladservices.com"
        rules = (
            Rule("google", "clash", "google", "Google", "HOST", hostname),
            Rule("direct", "clash", "direct-exception", "direct", "HOST-SUFFIX", hostname),
            Rule("reject", "clash", "reject", "reject", "HOST-KEYWORD", "adservice"),
            Rule("ai", "clash", "ai", "AI", "HOST", "example.apple.com"),
        )
        resolution = resolve_conflicts(audit_rules(rules))
        for target in ("quantumult-x", "mihomo"):
            with self.subTest(target=target):
                preview = build_priority_preview(resolution, target=target)
                self.assertEqual([rule.value for rule in preview.candidate_rules], ["example.apple.com"])
                self.assertTrue(any(item.expected_rule == rules[0] and
                                    item.disposition_reason == "priority-insertion-ineffective"
                                    for item in preview.items))
                trial = order_rules_for_category_providers(
                    resolution.rules, priority_rules=(*resolution.priority_override_rules, *preview.candidate_rules),
                )
                candidate, = preview.to_dict()["override_candidates"]
                for host in candidate["witnesses"]:
                    self.assertEqual(simulate_route(trial, RouteProbe(domain=host)).policy, candidate["rule"]["policy"])

    def test_apple_candidate_cannot_preempt_an_existing_business_override(self):
        hostname = "service.icloud.com"
        earlier = Rule("ai", "clash", "ai", "AI", "HOST-KEYWORD", "service")
        active = Rule("proxy", "clash", "proxy", "全球加速", "HOST", hostname)
        resolution = ResolutionResult((earlier, active), (), frozenset(),
                                      (RoutingConstraint(active, earlier, "existing override"),))
        self.assertEqual(resolution.priority_override_rules, (active,))
        preview = build_priority_preview(resolution, target="mihomo")
        self.assertEqual(preview.candidate_rules, ())
        item, = preview.items
        self.assertEqual(item.status, "review-required")
        self.assertEqual(item.disposition_reason, "priority-insertion-ineffective")
