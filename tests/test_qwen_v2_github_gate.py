import tempfile
import unittest
from pathlib import Path

from production.qwen_v2_github_gate import evaluate


class QwenV2GitHubGateTests(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory()
        self.root = Path(self.workspace.name) / "artifacts" / "qwen-v2"
        self.root.mkdir(parents=True)

    def tearDown(self):
        self.workspace.cleanup()

    def env(self):
        return {
            "GITHUB_ACTIONS": "true",
            "GITHUB_REPOSITORY": "BORELLITO/because-of-this-engine",
            "GITHUB_WORKSPACE": self.workspace.name,
        }

    def test_non_github_surface_is_blocked(self):
        report = evaluate(self.root, {"GITHUB_REPOSITORY": "BORELLITO/because-of-this-engine"})
        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(any("GITHUB_ACTIONS" in item for item in report["failures"]))

    def test_wrong_repository_and_episode_are_blocked(self):
        env = self.env()
        env["GITHUB_REPOSITORY"] = "other/repository"
        report = evaluate(self.root, env, episode_id="episode-005")
        self.assertEqual(report["status"], "BLOCKED")
        self.assertGreaterEqual(len(report["failures"]), 2)

    def test_github_surface_still_fails_closed_without_runtime(self):
        report = evaluate(self.root, self.env())
        self.assertEqual(report["status"], "BLOCKED")
        self.assertEqual(report["network_used"], False)
        self.assertEqual(report["tts_called"], False)
        self.assertEqual(report["download_attempted"], False)
        self.assertEqual(report["fallback_allowed"], False)
        self.assertIn("runtime_preflight", report)

    def test_root_cannot_escape_github_workspace(self):
        outside = Path(self.workspace.name).parent / "outside-qwen"
        report = evaluate(outside, self.env())
        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(any("inside GITHUB_WORKSPACE" in item for item in report["failures"]))


if __name__ == "__main__":
    unittest.main()
