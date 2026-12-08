import json
import subprocess
import sys
import shutil
import tempfile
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

    def test_audit_pass_is_not_longform_production_readiness(self):
        report = audit_repository(ROOT)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["status_scope"], "repository_consistency_only")
        self.assertEqual(report["longform_production"]["status"], "BLOCKED_FOR_PRODUCTION")
        self.assertFalse(report["longform_production"]["enabled"])
        self.assertFalse(report["longform_production"]["render_enabled"])

    def test_lane_drift_blocks_overall_audit_and_strict_cli(self):
        for field, invalid in (("no_cross_lane_import", False),
                               ("render_enablement", True),
                               ("reviewer_approval_required", False)):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as scratch:
                root = Path(scratch)
                files = (
                    "production/active_engine_policy.json",
                    "production/longform_candidate_policy_v1.json",
                    "production/immutable_core_policy_v1.json",
                    "README.md", "ESTADO_ATUAL.md", ".env.example",
                )
                for name in files:
                    (root / name).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(ROOT / name, root / name)
                candidate = root / files[1]
                policy = json.loads(candidate.read_text())
                policy[field] = invalid
                candidate.write_text(json.dumps(policy))
                report = audit_repository(root)
                self.assertEqual(report["lane_separation"]["status"], "BLOCKED")
                self.assertEqual(report["status"], "BLOCKED")
                self.assertIn("LANE_SEPARATION_INVALID",
                              {finding["code"] for finding in report["findings"]})
                strict = subprocess.run(
                    [sys.executable, "-m", "production.canonical_state_audit_v1",
                     "--repo-root", str(root), "--fail-on-blocked"],
                    cwd=ROOT, check=False, capture_output=True, text=True,
                )
                self.assertEqual(strict.returncode, 2, strict.stdout)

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
