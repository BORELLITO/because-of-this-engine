import json
import subprocess
import sys
import unittest
from pathlib import Path

from production.canonical_state_audit_v1 import audit_repository


ROOT = Path(__file__).resolve().parents[1]


class CanonicalStateAuditTests(unittest.TestCase):
    def test_current_repository_has_explicit_lane_separation(self):
        report = audit_repository(ROOT)

        self.assertEqual(report["status"], "PASS")
        self.assertTrue(report["read_only"])
        self.assertFalse(report["network_started"])
        self.assertFalse(report["engine_started"])
        self.assertFalse(report["media_generated"])
        self.assertFalse(report["publication_started"])
        self.assertEqual(report["lane_separation"]["status"], "PASS")
        self.assertEqual(report["lane_separation"]["longform_candidate"]["voice_profile"], "Qwen V2")
        self.assertEqual(report["findings"], [])

    def test_cli_is_non_mutating_and_returns_blocked_only_when_requested(self):
        command = [
            sys.executable,
            "production/canonical_state_audit_v1.py",
            "--repo-root",
            ".",
        ]
        result = subprocess.run(command, cwd=ROOT, check=False, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        report = json.loads(result.stdout)
        self.assertEqual(report["status"], "PASS")
        self.assertFalse(report["network_started"])

        strict = subprocess.run(
            [*command, "--fail-on-blocked"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(strict.returncode, 0)


if __name__ == "__main__":
    unittest.main()
