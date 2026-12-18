"""Regression tests for the Mihomo provider readiness gate."""
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from tools import validate_mihomo_providers as validator


class MihomoProviderReadinessTests(unittest.TestCase):
    def run_check(self, responses, times, cached=b"DOMAIN,example.test\n"):
        with TemporaryDirectory() as temp:
            home = Path(temp)
            provider_dir = home / "rule_providers"
            provider_dir.mkdir()
            safe = home / "candidate"
            safe.mkdir()
            (safe / "ai.list").write_bytes(b"DOMAIN,example.test\n")
            (provider_dir / "ai.list").write_bytes(cached)
            kernel = Mock()
            kernel.poll.return_value = None
            with (
                patch.object(validator, "build_opener") as build_opener,
                patch.object(validator.time, "monotonic", side_effect=times),
                patch.object(validator.time, "sleep") as sleep,
            ):
                opener = build_opener.return_value
                opener.open.side_effect = [BytesIO(response) for response in responses]
                validator.check_loaded(kernel, 1234, "test", {"ai": 1}, home, safe)
                return opener.open.call_count, sleep.call_count

    def test_null_then_loaded_waits_and_validates(self):
        self.assertEqual(
            self.run_check(
                [b'{"providers":null}', b'{"providers":{"ai":{"ruleCount":1}}}'],
                [0, 1, 2],
            ),
            (2, 1),
        )

    def test_null_until_deadline_still_fails(self):
        with self.assertRaisesRegex(RuntimeError, "provider initialization incomplete"):
            self.run_check([b'{"providers":null}'], [0, 1, 31])

    def test_loading_does_not_bypass_byte_validation(self):
        with self.assertRaisesRegex(ValueError, "cached bytes differ"):
            self.run_check(
                [b'{"providers":{"ai":{"ruleCount":1}}}'],
                [0, 1],
                cached=b"DOMAIN,wrong.test\n",
            )
