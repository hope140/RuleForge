from __future__ import annotations

import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ProfileDNSTests(unittest.TestCase):
    def test_dns_resolvers_in_both_profiles(self) -> None:
        mihomo = (ROOT / "profiles/mihomo/config.example.yaml").read_text(encoding="utf-8")
        qx = (ROOT / "profiles/quantumult-x/config.example.conf").read_text(encoding="utf-8")
        mihomo_dns = mihomo.split("\ndns:\n", 1)[1].split("\nproxy-providers:", 1)[0]
        qx_dns = qx.split("[dns]\n", 1)[1].split("\n[policy]", 1)[0]
        for target, section in (("mihomo", mihomo_dns), ("quantumult-x", qx_dns)):
            with self.subTest(target=target):
                self.assertNotRegex(
                    section, r"(?i)\b(?:223\.5\.5\.5|223\.6\.6\.6|2400:3200:|alidns\.(?:com|cn|net)\b)",
                )
        self.assertIn("  default-nameserver:\n    - 119.29.29.29\n    - 180.184.1.1\n", mihomo_dns)
        self.assertIn("  cache-algorithm: arc\n", mihomo_dns)
        for key in ("nameserver", "direct-nameserver", "proxy-server-nameserver"):
            self.assertIn(f'  {key}:\n    - "https://doh.pub/dns-query"\n    - 180.184.1.1\n', mihomo_dns)
        self.assertIn("no-system\n", qx_dns)
        self.assertIn("no-ipv6\n", qx_dns)
        self.assertIn("prefer-doh3\n", qx_dns)
        self.assertEqual([line for line in qx_dns.splitlines() if line.startswith("doh-server=")],
                         ["doh-server=https://doh.pub/dns-query, https://doh.360.cn/dns-query"])
        self.assertIn("server=119.29.29.29\n", qx_dns)
        self.assertIn("server=180.184.1.1\n", qx_dns)

    def test_profile_hardening_and_policy_alignment(self) -> None:
        mihomo = (ROOT / "profiles/mihomo/config.example.yaml").read_text(encoding="utf-8")
        qx = (ROOT / "profiles/quantumult-x/config.example.conf").read_text(encoding="utf-8")
        self.assertIn("\ngeodata-mode: true\n", mihomo)
        for block in mihomo.split("  - name: ")[1:]:
            if "    type: url-test\n" in block or block.startswith("特殊节点\n"):
                self.assertIn("    empty-fallback: REJECT\n", block)
        self.assertIn("  strict-route: true\n", mihomo)
        self.assertIn('    - "tcp://any:53"\n', mihomo)
        self.assertIn("\nsniffer:\n  enable: true\n  force-dns-mapping: true\n  parse-pure-ip: true\n  override-destination: true\n", mihomo)
        for domain in (
            "geosite:private", "geosite:connectivity-check", "+.push.apple.com", "+.ts.net",
            "+.msftconnecttest.com", "+.msftncsi.com", "+.stun.*.*", "+.cmpassport.com", "+.cmbchina.com",
        ):
            self.assertIn(f'    - "{domain}"', mihomo)
        self.assertIn("  - GEOSITE,private,DIRECT\n", mihomo)
        self.assertIn("  - GEOIP,private,DIRECT,no-resolve\n", mihomo)
        self.assertIn("static=苹果直连, direct, 苹果服务, 全球加速,", qx)
        self.assertIn("static=AI, 美国节点, 日本节点, 狮城节点, 台湾节点, 韩国节点, 特殊节点, 全球加速, 香港节点,", qx)
        self.assertIn("tolerance=50,", qx)
        self.assertIn("static=国际媒体, 香港节点, 台湾节点, 日本节点, 韩国节点, 狮城节点, 美国节点,", qx)
        self.assertIn("static=谷歌服务, 全球加速, ", qx)
        self.assertIn("static=GitHub, 全球加速, ", qx)
        self.assertIn("tag=BoxJS重写@chavyleung, update-interval=86400, opt-parser=false, enabled=false", qx)
        self.assertIn("host-suffix, lan, direct\n", qx)
        self.assertIn("ip-cidr, 169.254.0.0/16, direct\n", qx)
        self.assertIn("ip6-cidr, fc00::/7, direct\n", qx)
        self.assertLess(qx.index("geoip, cn, direct\n"), qx.index("geoip, cn-without-bgp, direct\n"))
        self.assertLess(qx.index("geoip, cn-without-bgp, direct\n"), qx.index("final, 兜底策略"))


class MihomoRegionFilterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        profile = (ROOT / "profiles/mihomo/config.example.yaml").read_text(encoding="utf-8")
        cls.filters = {}
        for block in profile.split("  - name: ")[1:]:
            name = block.splitlines()[0]
            if "    type: url-test\n" not in block:
                continue
            include = re.search(r"^    filter: (.+)$", block, re.MULTILINE)
            exclude = re.search(r"^    exclude-filter: (.+)$", block, re.MULTILINE)
            assert include is not None and exclude is not None
            cls.filters[name] = (
                re.compile(json.loads(include.group(1))),
                re.compile(json.loads(exclude.group(1))),
            )

    def matching_regions(self, node: str) -> list[str]:
        return [
            name
            for name, (include, exclude) in self.filters.items()
            if include.search(node) and not exclude.search(node)
        ]

    def test_region_names_and_numbered_codes_keep_their_region(self) -> None:
        cases = {
            "香港节点": ("香港 01", "港01", "HK01", "Hong Kong 01", "HongKong 01"),
            "台湾节点": ("台湾 01", "台01", "TW01", "Taiwan 01"),
            "日本节点": ("日本 01", "JP01", "Japan 01"),
            "韩国节点": ("韩国 01", "韩01", "KR01", "Korea 01", "🇰🇷 01"),
            "狮城节点": ("新加坡 01", "狮城 01", "狮01", "坡01", "SG01", "Singapore 01"),
            "美国节点": ("美国 01", "美01", "US01", "United States 01", "America 01"),
        }
        self.assertEqual(set(self.filters), set(cases))
        for region, nodes in cases.items():
            for node in nodes:
                with self.subTest(node=node):
                    self.assertEqual(self.matching_regions(node), [region])

    def test_short_codes_do_not_match_inside_unrelated_words(self) -> None:
        for node in (
            "Australia 01", "Austria 01", "Russia 01", "Business 01",
            "Ukraine 01", "ASGARD 01", "Network 01", "myJPClient 01",
            "完美专线", "全平台解锁", "大陆入口",
        ):
            with self.subTest(node=node):
                self.assertEqual(self.matching_regions(node), [])

    def test_flags_and_city_names_are_consistent_on_both_clients(self) -> None:
        for region, nodes in {
            "香港节点": ("🇭🇰 01", "九龙", "Kowloon"),
            "台湾节点": ("🇹🇼 01", "臺北", "Taipei 02"),
            "日本节点": ("🇯🇵 01", "東京", "大阪", "Tokyo 1"),
            "韩国节点": ("🇰🇷 01", "首尔", "Seoul 1"),
            "狮城节点": ("🇸🇬 01", "樟宜", "Changi 1"),
            "美国节点": ("🇺🇸 洛杉矶 01", "🇺🇸 纽约 02", "🇺🇸 03", "USA 04",
                        "Los Angeles", "New York 1", "西雅图", "San Jose"),
        }.items():
            for node in nodes:
                with self.subTest(node=node):
                    self.assertEqual(self.matching_regions(node), [region])
        for node in ("🇺🇸 东京", "🇯🇵-🇭🇰", "台湾 Los Angeles", "Seoul SG02", "Changi HK"):
            with self.subTest(node=node):
                self.assertEqual(self.matching_regions(node), [])

    def test_descriptive_words_do_not_exclude_correct_region(self) -> None:
        for node in ("Hong Kong Business 01", "香港 HK 每日专线", "香港 Network 01",
                     "香港 全平台解锁", "🇭🇰 完美专线 01"):
            with self.subTest(node=node):
                self.assertEqual(self.matching_regions(node), ["香港节点"])

    def test_multi_region_names_remain_outside_region_groups(self) -> None:
        for node in ("HK-SG 01", "香港 狮01", "日本 US01", "KR-TW 01", "Hong Kong United States 01"):
            with self.subTest(node=node):
                self.assertEqual(self.matching_regions(node), [])


class QuantumultXRegionFilterTests(MihomoRegionFilterTests):
    @classmethod
    def setUpClass(cls) -> None:
        profile = (ROOT / "profiles/quantumult-x/config.example.conf").read_text(encoding="utf-8")
        cls.filters = {
            name: re.compile(pattern)
            for name, pattern in re.findall(
                r"^url-latency-benchmark=([^,]+), server-tag-regex=([^,]+),", profile, re.MULTILINE
            )
        }
        match = re.search(r"^static=特殊节点, server-tag-regex=([^,]+),", profile, re.MULTILINE)
        assert match is not None
        cls.manual = re.compile(match.group(1))

    def matching_regions(self, node: str) -> list[str]:
        return [name for name, pattern in self.filters.items() if pattern.search(node)]

    def test_manual_group_includes_all_node_labels(self) -> None:
        for node in ("HK01", "HK-SG 01", "ASGARD 01"):
            self.assertRegex(node, self.manual)


if __name__ == "__main__":
    unittest.main()
