import unittest

from production.copilot_analysis_agents_v1 import AGENT_ORDER
from production.varginha_longform_contract_v21 import (
    LANE_ID,
    build_agent_plan,
    locked_contract,
    validate_record,
)
from production.varginha_longform_orchestrator_v21 import evaluate_record
from production.varginha_longform_engine_guard_v21 import evaluate as evaluate_guard


def base_record():
    contract = locked_contract()
    return {
        **contract,
        "status": "BLOCKED",
        "production_started": False,
        "selected_for_production": False,
        "fallback_used": False,
        "script": {"path": "narration/Varginha_0001_Narracao_EN_V4_2_9min.txt", "sha256": None},
        "voice_evidence": None,
        "visual_manifest": "visual/scene-asset-manifest.json",
        "story_architecture": "story-architecture.json",
        "agent_receipts": [],
    }


class VarginhaLongformMotorTests(unittest.TestCase):
    def test_exactly_eight_agents_in_required_order(self):
        plan = build_agent_plan("a" * 64)
        self.assertEqual([item["agent_id"] for item in plan], list(AGENT_ORDER))
        self.assertEqual(len(plan), 8)
        self.assertTrue(all(item["parallel"] is False for item in plan))
        self.assertTrue(all(item["can_start_engine"] is False for item in plan))

    def test_each_agent_has_distinct_responsibility_and_artifact(self):
        plan = build_agent_plan("a" * 64)
        self.assertEqual(len({item["expected_artifact"] for item in plan}), 8)
        self.assertTrue(all(item["responsibility"] for item in plan))

    def test_missing_qwen_and_script_evidence_stays_blocked_or_hold(self):
        report = validate_record(base_record())
        self.assertIn(report["status"], {"HOLD", "BLOCKED"})
        self.assertFalse(report["production_enablement"])
        self.assertFalse(report["tts_called"])

    def test_orchestrator_is_serial_and_never_production_enabled(self):
        report = evaluate_record(base_record())
        self.assertEqual(report["engine"], "Engine V2.1")
        self.assertEqual(report["orchestration"], "SEQUENTIAL_REUSE_CANONICAL_AGENT")
        self.assertEqual(report["agent_count"], 8)
        self.assertFalse(report["parallel"])
        self.assertEqual(report["max_mutating_subagents"], 1)
        self.assertFalse(report["production_enablement"])
        self.assertFalse(report["tts_called"])
        self.assertFalse(report["render_called"])

    def test_wrong_episode_is_rejected(self):
        record = base_record()
        record["episode_id"] = "episode-005"
        self.assertEqual(validate_record(record)["status"], "BLOCKED")

    def test_guard_rejects_non_github_surface(self):
        report = evaluate_guard(base_record(), {"GITHUB_ACTIONS": "false", "GITHUB_REPOSITORY": "BORELLITO/because-of-this-engine"})
        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(any("GITHUB_ACTIONS" in item for item in report["failures"]))


if __name__ == "__main__":
    unittest.main()
