from __future__ import annotations

import sys
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ruleforge.audit import audit_rules, resolve_conflicts
from ruleforge.model import Rule
from ruleforge.render import MIHOMO_RULES_BEGIN, MIHOMO_RULES_END, render_mihomo_rules, sync_mihomo_profile, sync_quantumultx_profile
from ruleforge.runtime import RouteProbe, simulate_route
from route_helpers import active_routes, policy_name


class PriorityRegressionTests(unittest.TestCase):
    def test_routed_ip_options_follow_policy(self) -> None:
        for kind, value in (("IP-CIDR", "91.108.4.0/22"), ("IP6-CIDR", "2001:b28:f23c::/48")):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temp:
                path = Path(temp) / "rules.yaml"
                rule = Rule("test", "clash", "proxy", "proxy", kind, value, ("no-resolve",))
                for entries in ([], [{"category": "privacy", "policy": "reject"}]):
                    render_mihomo_rules(entries, path, priority_rules=[rule])
                    native_type = "IP-CIDR6" if kind == "IP6-CIDR" else kind
                    self.assertIn(
                        f"{native_type},{value},全球加速,no-resolve",
                        path.read_text(encoding="utf-8"),
                    )

    def test_exact_conflict_loser_cannot_return_as_priority_override(self) -> None:
        winner = Rule("google", "surge", "google", "谷歌服务", "HOST", "mtalk.google.com")
        loser = Rule("direct", "surge", "china-direct", "direct", "HOST", "mtalk.google.com")
        broad = Rule("google", "surge", "google", "谷歌服务", "HOST-SUFFIX", "google.com")
        result = resolve_conflicts(audit_rules([winner, loser, broad]))
        self.assertIn(winner, result.rules)
        self.assertNotIn(loser, result.rules)
        self.assertNotIn(loser, result.priority_override_rules)
        self.assertTrue(set(result.priority_override_rules).issubset(result.rules))

    def test_profile_sync_preserves_unmanaged_settings_and_line_endings(self) -> None:
        generated = "# generated\nrules:\n  - RULE-SET,ai,AI\n"
        for newline in ("\n", "\r\n"):
            with self.subTest(newline=repr(newline)):
                prefix = newline.join(("mixed-port: 7890", "rule-providers:", "  ai: {type: file, path: ./ai.list}",
                                       "proxy-groups:", "  - name: AI", "    type: select", "    proxies: [DIRECT]",
                                       "rules:", "  - IP-CIDR,10.0.0.0/8,DIRECT", MIHOMO_RULES_BEGIN))
                suffix = newline.join((MIHOMO_RULES_END, "  - MATCH,兜底策略", ""))
                original = prefix + newline + "  - DOMAIN,stale.test,DIRECT" + newline + suffix
                updated = sync_mihomo_profile(original, generated)
                self.assertEqual(updated, prefix + newline + "  - RULE-SET,ai,AI" + newline + suffix)
                self.assertEqual(sync_mihomo_profile(updated, generated), updated)

    def test_profile_sync_rejects_missing_duplicate_or_reversed_markers(self) -> None:
        for content in ("rules:\n", MIHOMO_RULES_BEGIN * 2 + MIHOMO_RULES_END, MIHOMO_RULES_END + MIHOMO_RULES_BEGIN):
            with self.subTest(content=content), self.assertRaises(ValueError):
                sync_mihomo_profile(content, "rules:\n  - RULE-SET,ai,AI\n")

    def test_profile_sync_check_fails_without_writing_and_output_is_isolated(self) -> None:
        from ruleforge.cli import main

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            profile, rules, output = (root / name for name in ("profile.yaml", "rules.yaml", "assembled.yaml"))
            original = (
                "rule-providers:\n  ai: {type: file, path: ./ai.list}\n"
                "proxy-groups:\n  - name: AI\n    type: select\n    proxies: [DIRECT]\n"
                f"rules:\n{MIHOMO_RULES_BEGIN}\n  - DOMAIN,old.test,DIRECT\n{MIHOMO_RULES_END}\n"
            )
            profile.write_text(original, encoding="utf-8")
            rules.write_text("rules:\n  - RULE-SET,ai,AI\n", encoding="utf-8")
            args = ["sync-mihomo-profile", "--profile", str(profile), "--rules", str(rules)]
            self.assertEqual(main([*args, "--check"]), 1)
            self.assertEqual(profile.read_text(encoding="utf-8"), original)
            self.assertEqual(main([*args, "--output", str(output)]), 0)
            self.assertEqual(profile.read_text(encoding="utf-8"), original)
            self.assertIn("RULE-SET,ai,AI", output.read_text(encoding="utf-8"))
            self.assertEqual(main(args), 0)
            self.assertEqual(main([*args, "--check"]), 0)

    def test_committed_profile_matches_generated_routing_block(self) -> None:
        profile = (ROOT / "profiles/mihomo/config.example.yaml").read_text(encoding="utf-8")
        generated = (ROOT / "outputs/mihomo/rules.safe.yaml").read_text(encoding="utf-8")
        providers = (ROOT / "outputs/mihomo/rule-providers.safe.yaml").read_text(encoding="utf-8")
        self.assertEqual(profile, sync_mihomo_profile(profile, generated, providers=providers))

    def test_sync_refuses_incomplete_migrations_before_writing(self) -> None:
        from contextlib import redirect_stderr
        from io import StringIO
        from ruleforge.cli import main
        from ruleforge.render import MIHOMO_PROVIDERS_BEGIN, MIHOMO_PROVIDERS_END

        mihomo = (ROOT / "profiles/mihomo/config.example.yaml").read_text(encoding="utf-8")
        qx = (ROOT / "profiles/quantumult-x/config.example.conf").read_text(encoding="utf-8")
        cases = (
            ("mihomo", mihomo.replace(MIHOMO_PROVIDERS_BEGIN, "").replace(MIHOMO_PROVIDERS_END, ""),
             "providers marker"),
            ("mihomo", mihomo.replace("  - name: 苹果直连", "  - name: 旧苹果组"), "苹果直连"),
            ("qx", qx.replace("static=苹果直连,", "static=旧苹果组,"), "苹果直连"),
        )
        with tempfile.TemporaryDirectory() as temp:
            profile = Path(temp) / "user.conf"
            output = Path(temp) / "output"
            for client, content, message in cases:
                original = content.replace("\n", "\r\n").encode("utf-8")
                profile.write_bytes(original)
                path = ("mihomo/rules.safe.yaml" if client == "mihomo"
                        else "quantumult-x/filter_remote.safe.conf")
                for extra in ([], ["--check"], ["--output", str(output)]):
                    error = StringIO()
                    with self.subTest(client=client, message=message, args=extra), redirect_stderr(error):
                        self.assertEqual(main([f"sync-{client}-profile", "--profile", str(profile),
                                               "--rules", str(ROOT / "outputs" / path), *extra]), 1)
                        self.assertIn(message, error.getvalue())
                        self.assertEqual(profile.read_bytes(), original)
                        self.assertFalse(output.exists())

    def test_rule_set_references_require_matching_definitions(self) -> None:
        profile = (ROOT / "profiles/mihomo/config.example.yaml").read_text(encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing-provider"):
            sync_mihomo_profile(profile, "rules:\n  - RULE-SET,missing-provider,DIRECT\n")

    def test_emitted_priorities_only_contain_surviving_rules(self) -> None:
        for target in ("quantumult-x", "mihomo"):
            with self.subTest(target=target):
                root = ROOT / "outputs" / target
                build = json.loads((root / "build.json").read_text(encoding="utf-8"))
                safe = set()
                for entry in build["safe_categories"]:
                    for row in (ROOT / entry["file"]).read_text(encoding="utf-8").splitlines():
                        if row and not row.startswith("#"):
                            kind, value, *_ = row.split(",")
                            safe.add((kind, value, policy_name(entry["policy"])))
                count = 0
                if target == "quantumult-x":
                    for row in (root / "priority-overrides.safe.list").read_text(encoding="utf-8").splitlines():
                        row = row.strip()
                        if not row or row.startswith("#"):
                            continue
                        kind, value, policy, *_ = row.split(",")
                        self.assertIn((kind, value, policy_name(policy)), safe, row)
                        count += 1
                else:
                    for entry in build.get("priority_providers", ()):
                        for row in (ROOT / entry["file"]).read_text(encoding="utf-8").splitlines():
                            row = row.strip()
                            if not row or row.startswith("#"):
                                continue
                            kind, value, *_ = row.split(",")
                            self.assertIn((kind, value, policy_name(entry["policy"])), safe, row)
                            count += 1
                    inline_count = 0
                    for row in (root / "rules.safe.yaml").read_text(encoding="utf-8").splitlines():
                        row = row.strip().removeprefix("- ")
                        if not row or row.startswith(("#", "rules:", "RULE-SET,", "GEOSITE,")):
                            continue
                        kind, value, policy, *_ = row.split(",")
                        self.assertIn((kind, value, policy_name(policy)), safe, row)
                        count += 1
                        inline_count += 1
                    self.assertEqual(inline_count, 0)
                self.assertEqual(count, build["priority_override_rule_count"])

    def test_qx_sync_repairs_order_and_preserves_other_sections(self) -> None:
        original = "[policy]\r\nstatic=games, direct\r\n\r\n[filter_remote]\r\n"
        tail = "\r\n[rewrite_remote]\r\n# Local rewrite settings\r\n"
        first, second = "https://example.com/first", "https://example.com/second"
        generated = f"[filter_remote]\n{first}\n{second}\n"
        reversed_profile = original + f"{second}\r\n{first}\r\n" + tail
        expected = original + f"{first}\r\n{second}\r\n" + tail
        self.assertEqual(sync_quantumultx_profile(reversed_profile, generated), expected)
        self.assertEqual(sync_quantumultx_profile(expected, generated), expected)

    def test_existing_qx_subscriptions_keep_xbox_downloads_before_microsoft(self) -> None:
        from route_helpers import qx_routes
        lines = (ROOT / "outputs/quantumult-x/filter_remote.safe.conf").read_text(encoding="utf-8").splitlines()
        # Before the region update, the game-download list followed Microsoft.
        download = next(line for line in lines if "/game-download.list," in line)
        lines.remove(download)
        lines.append(download)
        with tempfile.TemporaryDirectory() as temp:
            legacy = Path(temp) / "old.conf"
            legacy.write_text("\n".join(lines), encoding="utf-8")
            routes = qx_routes(ROOT, legacy)
            for host in ("assets1.xboxlive.cn", "assets2.xboxlive.cn", "d1.xboxlive.cn", "d2.xboxlive.cn",
                         "assets1.xboxlive.com", "assets2.xboxlive.com", "xvcf1.xboxlive.com",
                         "xvcf2.xboxlive.com", "download.xbox.com"):
                self.assertEqual(simulate_route(routes, RouteProbe(domain=host)).policy, "游戏下载", host)
            self.assertEqual(simulate_route(routes, RouteProbe(domain="xsts.auth.xboxlive.com")).policy, "微软服务")

    def test_emitted_routes_enforce_priority_and_exact_conflict_decisions(self) -> None:
        expected = {
            "c.mi.com": "全球加速",
            "apple-relay.cloudflare.com": "苹果服务",
            "cp4.cloudflare.com": "苹果服务",
            "store.steampowered.com": "游戏商店",
            "login.steampowered.com": "游戏商店",
            "api.steampowered.com": "游戏商店",
            "steamcommunity.com": "游戏商店",
            "cmp1-hkg1.steamserver.net": "direct",
            "cmp2-dfw2.steamserver.net": "direct",
            "ext1-maa2.steamserver.net": "direct",
            "ext2-maa2.steamserver.net": "direct",
            "cdn.steamusercontent.com": "游戏商店",
            "store.epicgames.com": "游戏商店",
            "account-public-service-prod03.ol.epicgames.com": "游戏商店",
            "launcherwaitingroom-public-service-prod06.ol.epicgames.com": "游戏商店",
            "launcher-website-prod07.ol.epicgames.com": "游戏商店",
            "accounts.launcher-website-prod07.ol.epicgames.com": "游戏商店",
            "accountportal-website-prod07.ol.epicgames.com": "游戏商店",
            "static-assets-prod.epicgames.com": "游戏商店",
            "store-site-backend-static.ak.epicgames.com": "游戏商店",
            "store-content.ak.epicgames.com": "游戏商店",
            "library-service.live.use1a.on.epicgames.com": "游戏商店",
            "datastorage-public-service-liveegs.live.use1a.on.epicgames.com": "游戏商店",
            "cache14-dfw2.steamcontent.com": "游戏下载",
            "steampipe.akamaized.net": "游戏下载",
            "client-update.steamstatic.com": "游戏下载",
            "client-update.fastly.steamstatic.com": "游戏下载",
            "client-update.akamai.steamstatic.com": "游戏下载",
            "download2.epicgames.com": "游戏下载",
            "epicgames-download1.akamaized.net": "游戏下载",
            "assets1.xboxlive.com": "游戏下载",
            "assets1.xboxlive.cn": "游戏下载",
            "assets2.xboxlive.com": "游戏下载",
            "download.xbox.com": "游戏下载",
            "xvcf1.xboxlive.com": "游戏下载",
            "xvcf2.xboxlive.com": "游戏下载",
            "tlu.dl.delivery.mp.microsoft.com": "微软下载",
            "dl.delivery.mp.microsoft.com": "微软下载",
            "fe3.delivery.mp.microsoft.com": "微软服务",
            "displaycatalog.mp.microsoft.com": "微软服务",
            "xsts.auth.xboxlive.com": "微软服务",
            "account.xbox.com": "微软服务",
            "open.spotify.com": "国际媒体",
            "trae.ai": "AI",
            "marscode.com": "AI",
            "api-glb-sea.smoot.apple.com": "苹果服务",
            "tvbtracking.azurewebsites.net": "国际媒体",
            "beacons.gvt2.com": "谷歌服务",
            "icloud.cn": "苹果直连",
            "www.icloud.cn": "苹果直连",
            "icloud.com.cn": "苹果直连",
            "gs2.ww.prod.dl.playstation.net": "游戏下载",
            "atum.hac.lp1.d4c.nintendo.net": "游戏下载",
            "origin-a.akamaihd.net": "游戏下载",
            "127.skk.moe": "direct",
            "cn.windowssearch.com": "direct",
            "test.cn.windowssearch.com": "direct",
            "ctldl.windowsupdate.com": "direct",
            "www.msftconnecttest.com": "direct",
            "ipv6.msftconnecttest.com": "direct",
            "dns.msftncsi.com": "direct",
            "www.msftncsi.com": "direct",
            "p2pupdate.gamedl.qq.com": "游戏下载",
            "p2pupgrade.gamedl.qq.com": "游戏下载",
            "apd-pcdnwxlogin.teg.tencent-cloud.net": "reject",
            "antigravity.google": "AI",
            "antigravity.google.com": "AI",
            "antigravity-pa.googleapis.com": "AI",
            "cloudcode-pa.googleapis.com": "AI",
            "guzzoni.apple.com": "苹果服务",
            "guzzoni.smoot.apple.com": "苹果服务",
            "seed.siri.apple.com": "苹果服务",
            "music.apple.com": "苹果服务",
            "amp-api.media.apple.com": "苹果服务",
            "apps.apple.com": "苹果直连",
            "weather-data.apple.com": "苹果直连",
            "weather-analytics-events.apple.com": "reject",
            "test-content.icloud.com.cn": "苹果直连",
            "azuremigrate.download.prss.microsoft.com": "direct",
        }
        for target in ("quantumult-x", "mihomo"):
            for profile in (False, True):
                with self.subTest(target=target, profile=profile):
                    rules = active_routes(ROOT, target, profile=profile)
                    for domain, policy in expected.items():
                        result = simulate_route(rules, RouteProbe(domain=domain))
                        self.assertIsNotNone(result, domain)
                        self.assertEqual(result.policy, policy, domain)
                    for domain in ("ipv6check-http.steamserver.net", "ye1.c.lencr.org", "other.akamaized.net"):
                        result = simulate_route(rules, RouteProbe(domain=domain))
                        if result is not None:
                            self.assertNotIn(result.policy, {"游戏商店", "游戏下载"}, domain)
                    for host in ("ipv6check-http.steamserver.net", "other.steamserver.net"):
                        result = simulate_route(rules, RouteProbe(domain=host, process="steam.exe"))
                        if result is not None:
                            self.assertNotEqual(result.policy, "direct", host)
                    if target == "mihomo":
                        for executable in ("aria2c.exe", "Motrix.exe", "TinyDL64.exe", "Thunder.exe"):
                            for domain in ("github.com", "download.microsoft.com", "tvbtracking.azurewebsites.net"):
                                match = simulate_route(rules, RouteProbe(process=executable, domain=domain))
                                self.assertEqual(match.policy, "direct", (executable, domain))
                            hit = simulate_route(rules, RouteProbe(process=executable, domain="api.statsig.com"))
                            self.assertEqual(hit.policy, "reject")
                        for other in ("chrome.exe", "BaiduNetdisk.exe", "aria2c.exe.old"):
                            self.assertEqual(simulate_route(rules, RouteProbe(process=other, domain="github.com")).policy,
                                             "GitHub")
                        for executable in (
                            "qbittorrent.exe",
                            "aria2c.exe",
                            "TinyDL64.exe",
                            "TinyDL.exe",
                            "TenioDL.exe",
                            "DownloadSDKServer.exe",
                            "Thunder.exe",
                            "BitComet_x64.exe",
                            "BaiduNetdisk.exe",
                            "aDrive.exe",
                            "QuarkCloudDrive.exe",
                            "SunloginClient.exe",
                            "ToDesk_Service.exe",
                            "localsend_app.exe",
                        ):
                            result = simulate_route(rules, RouteProbe(process=executable))
                            self.assertIsNotNone(result, executable)
                            self.assertEqual(result.policy, "direct")
                    result = simulate_route(rules, RouteProbe(ip="23.211.15.99"))
                    self.assertIsNotNone(result)
                    self.assertEqual(result.policy, "国际媒体")
                    mtalk = simulate_route(rules, RouteProbe(domain="mtalk.google.com"))
                    self.assertIsNotNone(mtalk)
                    self.assertEqual(mtalk.policy, "direct")


    def test_xbox_china_download_hosts_precede_microsoft_without_claiming_other_services(self) -> None:
        downloads = ("assets1.xboxlive.cn", "assets2.xboxlive.cn", "d1.xboxlive.cn", "d2.xboxlive.cn")
        unchanged = {
            "login.live.com": "微软服务",
            "login.microsoftonline.com": "微软服务",
            "user.auth.xboxlive.com": "微软服务",
            "xsts.auth.xboxlive.com": "微软服务",
            "account.xbox.com": "微软服务",
            "xboxlive.cn": "微软服务",
            "login.xboxlive.cn": "微软服务",
            "other.xboxlive.cn": "微软服务",
            "sub.assets2.xboxlive.cn": "微软服务",
            "dl.delivery.mp.microsoft.com": "微软下载",
            "tlu.dl.delivery.mp.microsoft.com": "微软下载",
        }
        for target in ("quantumult-x", "mihomo"):
            for profile in (False, True):
                with self.subTest(target=target, profile=profile):
                    rules = active_routes(ROOT, target, profile=profile)
                    for host in downloads:
                        hit = simulate_route(rules, RouteProbe(domain=host))
                        self.assertIsNotNone(hit, host)
                        self.assertEqual(hit.policy, "游戏下载", host)
                        self.assertEqual((hit.rule.rule_type, hit.rule.value), ("HOST", host))
                    for host, policy in unchanged.items():
                        hit = simulate_route(rules, RouteProbe(domain=host))
                        self.assertIsNotNone(hit, host)
                        self.assertEqual(hit.policy, policy, host)

    def test_client_templates_keep_downloads_direct_and_service_groups_selectable(self) -> None:
        mihomo = (ROOT / "profiles/mihomo/config.example.yaml").read_text(encoding="utf-8")
        qx = (ROOT / "profiles/quantumult-x/config.example.conf").read_text(encoding="utf-8")
        for name, mihomo_default, qx_default in (
            ("微软服务", "全球加速", "全球加速"),
            ("微软下载", "DIRECT", "direct"),
            ("游戏商店", "全球加速", "全球加速"),
            ("游戏下载", "DIRECT", "direct"),
        ):
            with self.subTest(group=name):
                block = mihomo.split(f"  - name: {name}\n", 1)[1].split("  - name: ", 1)[0]
                self.assertIn(f"    proxies: [{mihomo_default}, ", block)
                self.assertIn(f"static={name}, {qx_default}, ", qx)
        for removed in ("Spotify", "海外抖音"):
            self.assertNotIn(f"  - name: {removed}\n", mihomo)
            self.assertNotIn(f"static={removed}, ", qx)


if __name__ == "__main__":
    unittest.main()
