from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ruleforge.cli import main
from ruleforge.preflight import TARGETS


def snapshot(root, target, sources, categories):
    directory = root / target
    safe = directory / "categories" / "safe"
    safe.mkdir(parents=True)
    (directory / "build.json").write_text(json.dumps({
        "manifest": {
            "target": target,
            "sources": [{"id": name, "category": category, "enabled": True} for name, category in sources],
        },
        "sources": [{"id": name, "rule_count": count} for (name, _), count in sources.items()],
        "enabled_source_count": len(sources),
        "priority_override_rule_count": 0,
        "safe_categories": [
            {"category": name, "filename": name + ".list", "rule_count": count}
            for name, count in categories.items()
        ],
        "fetch_error_count": 0,
        "parse_issue_count": 0,
        "unresolved_conflict_count": 0,
    }), encoding="utf-8")
    if target == "mihomo":
        (directory / "rules.safe.yaml").write_text("rules:\n  - RULE-SET,ai,AI\n", encoding="utf-8")
        (directory / "rule-providers.safe.yaml").write_text("rule-providers:\n  ai:\n", encoding="utf-8")
    else:
        (directory / "filter_remote.safe.conf").write_text(
            "[filter_remote]\nhttps://example.org/priority-overrides.safe.list,enabled=true\n", encoding="utf-8",
        )
        (directory / "priority-overrides.safe.list").write_text("# no overrides\n", encoding="utf-8")
    for name, count in categories.items():
        (safe / (name + ".list")).write_text(
            "# comment\n" + "".join(f"DOMAIN,example{i}.test\n" for i in range(count)),
            encoding="utf-8",
        )


class ReleaseGuardTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.baseline = Path(scratch.name) / "baseline"
        self.candidate = Path(scratch.name) / "candidate"
        self.baseline.mkdir()

    def check_release(self):
        output = io.StringIO()
        with redirect_stdout(output):
            rc = main(["check-release", "--baseline", str(self.baseline), "--candidate", str(self.candidate)])
        return rc, output.getvalue()

    def test_blocks_source_and_safe_category_drops_across_targets(self):
        for target in TARGETS:
            snapshot(self.baseline, target, {("tracking", "privacy"): 90}, {"privacy": 87})
        snapshot(self.candidate, "quantumult-x", {("tracking", "privacy"): 45}, {"privacy": 87})
        snapshot(self.candidate, "mihomo", {("tracking", "privacy"): 90}, {"privacy": 43})
        rc, output = self.check_release()
        self.assertEqual(rc, 1)
        self.assertIn("BLOCK quantumult-x source tracking: 90 → 45", output)
        self.assertIn("BLOCK mihomo safe category privacy: 87 → 43", output)

    def test_minor_drops_and_explicit_manifest_removal_pass(self):
        for target in TARGETS:
            snapshot(self.baseline, target, {("small", "ai"): 10, ("retired", "cloud"): 80}, {"ai": 10, "cloud": 80})
            snapshot(self.candidate, target, {("small", "ai"): 8, ("new", "privacy"): 2}, {"ai": 8, "privacy": 2})
        rc, output = self.check_release()
        self.assertEqual(rc, 0)
        self.assertIn("source retired: removed by candidate manifest (80 → —)", output)
        self.assertIn("safe category cloud: removed by candidate manifest (80 → —)", output)

    def test_first_generation_and_missing_candidate_file(self):
        for target in TARGETS:
            snapshot(self.candidate, target, {("test", "ai"): 2}, {"ai": 2})
        rc, output = self.check_release()
        self.assertEqual(rc, 0)
        self.assertIn("first generation", output)
        (self.candidate / "mihomo/categories/safe/ai.list").unlink()
        rc, output = self.check_release()
        self.assertEqual(rc, 1)
        self.assertIn("BLOCK mihomo", output)
        self.assertIn("ai.list", output)

    def test_missing_truncated_or_disconnected_priority_resources_block_release(self):
        for target in TARGETS:
            snapshot(self.candidate, target, {("sample", "ai"): 2}, {"ai": 2})
        mihomo = self.candidate / "mihomo"
        qx = self.candidate / "quantumult-x"
        qx_build = qx / "build.json"
        qx_data = json.loads(qx_build.read_text(encoding="utf-8"))
        qx_data["priority_override_rule_count"] = 1
        qx_build.write_text(json.dumps(qx_data), encoding="utf-8")
        (qx / "priority-overrides.safe.list").write_text("host,sample.example,direct\n", encoding="utf-8")
        (mihomo / "priority").mkdir()
        priority = mihomo / "priority/priority-direct.list"
        priority.write_text("DOMAIN,sample.example\n", encoding="utf-8")
        routes = mihomo / "rules.safe.yaml"
        routes.write_text("rules:\n  - RULE-SET,priority-direct,DIRECT\n", encoding="utf-8")
        providers = mihomo / "rule-providers.safe.yaml"
        providers.write_text("rule-providers:\n  priority-direct:\n", encoding="utf-8")
        build = mihomo / "build.json"
        data = json.loads(build.read_text(encoding="utf-8"))
        data.update(priority_override_rule_count=1, priority_providers=[{
            "category": "priority-direct", "filename": priority.name,
            "file": "outputs/mihomo/priority/priority-direct.list", "rule_count": 1, "policy": "DIRECT",
        }])
        build.write_text(json.dumps(data), encoding="utf-8")
        self.assertEqual(self.check_release()[0], 0)
        for path in (priority, qx / "priority-overrides.safe.list", routes,
                     providers, qx / "filter_remote.safe.conf"):
            with self.subTest(path=path.name):
                original = path.read_bytes()
                path.unlink()
                self.assertEqual(self.check_release()[0], 1)
                path.write_bytes(b"# truncated\n")
                self.assertEqual(self.check_release()[0], 1)
                path.write_bytes(original)
        self.assertEqual(self.check_release()[0], 0)

    def test_legacy_inline_priorities_and_sharp_priority_loss(self):
        for root in (self.baseline, self.candidate):
            for target in TARGETS:
                snapshot(root, target, {("sample", "ai"): 2}, {"ai": 2})
            count = 21 if root == self.baseline else 10
            build = root / "mihomo/build.json"
            data = json.loads(build.read_text(encoding="utf-8"))
            data["priority_override_rule_count"] = count
            build.write_text(json.dumps(data), encoding="utf-8")
            (root / "mihomo/rules.safe.yaml").write_text(
                "rules:\n" + "".join(f"  - DOMAIN,d{i}.example,DIRECT\n" for i in range(count)),
                encoding="utf-8",
            )
        rc, output = self.check_release()
        self.assertEqual(rc, 1)
        self.assertIn("BLOCK mihomo priority rules: 21 → 10", output)

    def test_partial_baseline_is_an_error_and_nonempty_category_cannot_vanish(self):
        snapshot(self.baseline, "mihomo", {("tiny", "ai"): 2}, {"ai": 2})
        for target in TARGETS:
            snapshot(self.candidate, target, {("tiny", "ai"): 2}, {"ai": 0})
        rc, output = self.check_release()
        self.assertEqual(rc, 1)
        self.assertIn("BLOCK quantumult-x", output)
        self.assertIn("BLOCK mihomo safe category ai: 2 → 0", output)
