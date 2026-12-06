import json
import subprocess
import sys
import unittest
from pathlib import Path

from production.canonical_state_audit_v1 import audit_repository


ROOT = Path(__file__).resolve().parents[1]


class CanonicalStateAuditTests(unittest.TestCase):
    def test_current_repository_exposes_blocking_authority_ambiguity(self):
        report = audit_repository(ROOT)

        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(report["read_only"])
        self.assertFalse(report["network_started"])
        self.assertFalse(report["engine_started"])
        self.assertFalse(report["media_generated"])
        self.assertFalse(report["publication_started"])
        codes = {item["code"] for item in report["findings"]}
        self.assertIn("EDITORIAL_FORMAT_CONFLICT", codes)
        self.assertIn("VOICE_PROFILE_CONFLICT", codes)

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
        self.assertEqual(report["status"], "BLOCKED")
        self.assertFalse(report["network_started"])

        strict = subprocess.run(
            [*command, "--fail-on-blocked"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(strict.returncode, 2)


if __name__ == "__main__":
    unittest.main()
