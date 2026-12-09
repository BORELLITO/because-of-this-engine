"""Synthetic only; a passing test is not evidence of a real clearance."""
import copy
import unittest

from production.documentary_plan_v51 import CONTROLS, inspect_plan, plan_digest, check
from production.varginha_longform_preflight_v21 import sha
from test_varginha_longform_preflight_v21 import MAIN, INTRO, fixture


def plan():
    return {
        "schema": "documentary-plan-v5.1", "lane_id": "VARGINHA_LONGFORM_QWEN_V2",
        "episode_id": "varginha-0001", "language": "en-US", "fps": 60, "frame_count": 32400,
        "frozen": {"intro_sha256": INTRO, "script_sha256": "a"*64,
                   "narration_sha256": "b"*64, "score_sha256": "c"*64},
        "continuity": dict.fromkeys(("current_version", "last_decision", "preserve", "pending", "next_step"), "synthetic"),
        "controls": {n: {"state": "TESTED", "evidence": "synthetic"} for n in CONTROLS},
        "assets": {"a": {"kind": "RECONSTRUCTION", "state": "CLEARED", "commercial_use": True,
                         "modified": False, "sha256": "2" * 64,
                         **dict.fromkeys(("source", "author", "date", "license", "license_evidence", "credit", "allowed_context"), "synthetic")}},
        "shots": [dict(id="S1", in_frame=0, out_frame=16200, purpose="context",
                       narrated_idea="synthetic", cut_reason="narration", caption_zone="lower",
                       classification="TESTIMONY", claim_source="synthetic", on_screen_disclosure="Reconstruction",
                       asset_ids=["a"]), dict(id="S2", in_frame=16200, out_frame=32400, purpose="context",
                       narrated_idea="synthetic", cut_reason="sound", caption_zone="lower",
                       classification="TESTIMONY", claim_source="synthetic", on_screen_disclosure="Reconstruction",
                       asset_ids=["a"])]}


class DocumentaryPlan(unittest.TestCase):
    def test_positive_plan_never_grants_execution(self):
        result = inspect_plan(plan(), require_evidence=True)
        self.assertEqual(result["status"], "PLAN_CHECKED")
        self.assertFalse(result["can_start_engine"] or result["can_render"] or result["can_publish"])

    def test_bad_timeline(self):
        for start in [16199, 16201, True]:
            with self.subTest(start=start):
                p = plan()
                p["shots"][1]["in_frame"] = start
                self.assertEqual(inspect_plan(p)["status"], "BLOCKED")

    def test_unlicensed_asset_and_modification(self):
        for updates in [{"commercial_use": False}, {"modified": True, "adaptation_allowed": False},
                        {"license_evidence": ""}]:
            with self.subTest(updates=updates):
                p = plan()
                p["assets"]["a"].update(updates)
                self.assertEqual(inspect_plan(p)["status"], "HOLD")

    def test_rejected_missing_or_mislabelled_asset(self):
        for state in ["rejected", "unknown", "unlabelled", "malformed_kind"]:
            with self.subTest(state=state):
                p = plan()
                if state == "rejected":
                    p["assets"]["a"]["state"] = "REJECTED"
                elif state == "unknown":
                    p["shots"][0]["asset_ids"] = ["missing"]
                elif state == "unlabelled":
                    p["shots"][0].pop("on_screen_disclosure")
                else:
                    p["assets"]["a"]["kind"] = {}
                self.assertEqual(inspect_plan(p)["status"], "BLOCKED")

    def test_planned_is_not_tested(self):
        p = plan()
        p["controls"]["mix"]["state"] = "PLANNED"
        self.assertEqual(inspect_plan(p)["status"], "PLAN_CHECKED")
        self.assertEqual(inspect_plan(p, require_evidence=True)["status"], "HOLD")

    def test_required_plan_missing(self):
        r = check(fixture(), trusted_main=MAIN, trusted_intro=INTRO, require_master_v5=True)
        self.assertEqual(r["reason"], "documentary_plan_required")

    def test_guard_never_downgrades_wrong_lane(self):
        record = fixture()
        record["lane_id"] = "V21_HISTORICAL_COMPATIBILITY"
        r = check(record, trusted_main=MAIN, trusted_intro=INTRO)
        self.assertEqual((r["status"], r["reason"]), ("BLOCKED", "cross_lane_import"))

    def test_placeholder_is_not_disclosure(self):
        p = plan()
        p["shots"][0]["on_screen_disclosure"] = " NONE "
        self.assertEqual(inspect_plan(p)["status"], "BLOCKED")

    def test_legacy_still_works(self):
        r = check(fixture(), trusted_main=MAIN, trusted_intro=INTRO, require_master_v5=False)
        self.assertEqual(r["next"], "reviewer")

    def test_plan_anchor_mismatch(self):
        p = plan()
        p["frozen"]["intro_sha256"] = "d"*64
        r = check(fixture(), trusted_main=MAIN, trusted_intro=INTRO, documentary_plan=p)
        self.assertEqual(r["reason"], "documentary_plan_anchor_mismatch")

    def test_plan_evidence_is_bound_to_review(self):
        p, record = plan(), fixture()
        timeline = next(row for row in record["receipts"] if row["stage"] == "timeline")
        timeline["evidence"].update(documentary_plan_sha256=plan_digest(p), narration_sha256="b"*64)
        prefix = sha(record["receipts"][0])
        for row in record["receipts"][1:]:
            row["input_sha256"] = prefix
            prefix = sha(row)
        valid = check(record, trusted_main=MAIN, trusted_intro=INTRO, documentary_plan=p)
        self.assertEqual((valid["status"], valid["next"]), ("HOLD", "reviewer"))
        changed = copy.deepcopy(p)
        changed["shots"][0]["cut_reason"] = "a different shot"
        self.assertEqual(check(record, trusted_main=MAIN, trusted_intro=INTRO,
                               documentary_plan=changed)["reason"], "documentary_plan_not_bound_to_timeline")
