import json
import tempfile
import unittest
from pathlib import Path

from production.runflow import build_plan, load_request
from production.runflow_preparation_gate_v21 import build_preparation_report


REPO_ROOT = Path(__file__).resolve().parents[1]
EPISODE_ROOT = REPO_ROOT / "episodes" / "varginha-0001"


class VarginhaRunflowRouteTests(unittest.TestCase):
    def test_varginha_request_does_not_require_charon_checkpoint(self):
        with tempfile.TemporaryDirectory() as directory:
            request_path = Path(directory) / "request.json"
            request_path.write_text(json.dumps({
                "episode_id": "varginha-0001",
                "source_run_id": "",
                "source_artifact_name": "",
                "mode": "preview",
                "project": "BECAUSE OF THIS",
                "repository": "BORELLITO/because-of-this-engine",
            }), encoding="utf-8")
            request = load_request(request_path, repo_root=REPO_ROOT)
        plan = build_plan(request, repo_root=REPO_ROOT)
        self.assertEqual(plan["status"], "RUNFLOW_READY")
        self.assertEqual(plan["source_checkpoint"]["kind"], "qwen_v2_longform_runtime")
        self.assertTrue(all("charon" not in str(stage).lower() for stage in plan["stages"]))
        stage_ids = [stage["id"] for stage in plan["stages"]]
        self.assertLess(stage_ids.index("qwen_runtime_preflight"), stage_ids.index("agent_research_analyst"))
        self.assertLess(stage_ids.index("agent_delivery_agent"), stage_ids.index("varginha_scoped_guard"))

    def test_varginha_preparation_uses_scoped_lane_and_stays_blocked(self):
        record = json.loads((EPISODE_ROOT / "production-record.json").read_text(encoding="utf-8"))
        report = build_preparation_report(
            repo_root=REPO_ROOT,
            episode_root=EPISODE_ROOT,
            record=record,
        )
        self.assertFalse(report["runflow_eligible"])
        self.assertFalse(report["production_started"])
        self.assertIn("varginha-longform-qwen-v2", report["lane_id"])
        self.assertNotIn("unsupported_non_brazil_package", report.get("receipt_policy", ""))

    def test_workflow_has_explicit_varginha_exclusion_for_generic_media_steps(self):
        workflow = (REPO_ROOT / ".github/workflows/because-of-this-runflow.yml").read_text(encoding="utf-8")
        self.assertIn("inputs.episode_id != 'varginha-0001'", workflow)
        self.assertIn("inputs.episode_id == 'varginha-0001'", workflow)


if __name__ == "__main__":
    unittest.main()
