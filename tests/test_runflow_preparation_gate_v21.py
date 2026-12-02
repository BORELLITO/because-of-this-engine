import json
import tempfile
import unittest
from pathlib import Path

from production.runflow import build_plan, resolve_episode_root
from production.runflow_preparation_gate_v21 import (
    REQUIRED_BRAZIL_FILES,
    build_preparation_report,
)
from production.skills_registry_v21 import validate_skill_registry


class RunflowPreparationGateTests(unittest.TestCase):
    def test_brazil_receipts_use_the_existing_episode_staging_root(self):
        self.assertEqual(REQUIRED_BRAZIL_FILES, (
            "flow-receipts.json",
            "agent-receipts.json",
            "queue-state.json",
            "clip-selection-dossier.json",
        ))

    def test_canonical_skill_registry_is_eight_agent_sequential_and_zero_cost(self):
        report = validate_skill_registry()
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["skill_count"], 8)
        self.assertEqual(report["canonical_agents"], [
            "research_analyst",
            "factual_reviewer",
            "story_editorial_agent",
            "rights_provenance_agent",
            "visual_continuity_agent",
            "timeline_caption_agent",
            "qa_release_reviewer",
            "delivery_agent",
        ])
        self.assertFalse(report["parallel"])
        self.assertFalse(report["network_started"])
        self.assertFalse(report["can_start_engine"])
        self.assertEqual(report["estimated_cost_cents"], 0)

    def test_historical_preview_uses_explicit_compatibility_lane(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "because-of-this-engine"
            episode = root / "episodes" / "episode-005"
            episode.mkdir(parents=True)
            report = build_preparation_report(
                repo_root=root,
                episode_root=episode,
                record={"episode_id": "episode-005", "editorial_mode": "factual_documentary"},
            )
            self.assertEqual(report["status"], "RUNFLOW_PREPARATION_COMPATIBILITY_PASS")
            self.assertTrue(report["runflow_eligible"])
            self.assertEqual(report["receipt_policy"], "historical_package_compatibility")

    def test_unregistered_non_brazil_package_cannot_bypass_preparation(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "because-of-this-engine"
            episode = root / "episodes" / "episode-999"
            episode.mkdir(parents=True)
            report = build_preparation_report(
                repo_root=root,
                episode_root=episode,
                record={"episode_id": "episode-999", "editorial_mode": "factual_documentary"},
            )
            self.assertEqual(report["status"], "RUNFLOW_PREPARATION_BLOCKED")
            self.assertFalse(report["runflow_eligible"])
            self.assertIn("unsupported_non_brazil_package", report["receipt_policy"])


    def test_brazil_files_blocks_without_real_preparation_receipts(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "because-of-this-engine"
            episode = root / "episodes" / "brazil-files" / "episode-001"
            episode.mkdir(parents=True)
            report = build_preparation_report(
                repo_root=root,
                episode_root=episode,
                record={"episode_id": "episode-001", "editorial_era": "BRAZIL_FILES"},
            )
            self.assertEqual(report["status"], "RUNFLOW_PREPARATION_BLOCKED")
            self.assertFalse(report["runflow_eligible"])
            self.assertTrue(any("flow-receipts.json" in error for error in report["errors"]))

    def test_runflow_resolves_brazil_files_namespace_and_exposes_gate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "because-of-this-engine"
            episode = root / "episodes" / "brazil-files" / "episode-001"
            (episode / "visual").mkdir(parents=True)
            record = {
                "episode_id": "episode-001",
                "editorial_era": "BRAZIL_FILES",
                "canonical_engine_version": 2.1,
                "caption_artifact_evidence": {
                    "workflow_run_id": 1,
                    "artifact_name": "approved-captioned-checkpoint",
                },
            }
            (episode / "production-record.json").write_text(json.dumps(record))
            (episode / "story-architecture.json").write_text("{}")
            (episode / "visual" / "scene-asset-manifest.json").write_text("{}")
            self.assertEqual(
                resolve_episode_root(root, "episode-001").relative_to(root).as_posix(),
                "episodes/brazil-files/episode-001",
            )
            plan = build_plan(
                {
                    "episode_id": "episode-001",
                    "mode": "preview",
                    "source_run_id": "1",
                    "source_artifact_name": "approved-captioned-checkpoint",
                },
                repo_root=root,
            )
            self.assertEqual(plan["status"], "RUNFLOW_READY")
            self.assertEqual(plan["episode_root"], "episodes/brazil-files/episode-001")
            self.assertEqual(plan["stages"][0]["id"], "editorial_preparation")


if __name__ == "__main__":
    unittest.main()
