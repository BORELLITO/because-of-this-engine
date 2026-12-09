"""Synthetic only; a passing test is not evidence of a real clearance."""
import copy
import unittest

from production.documentary_plan_v51 import (
    CHANNEL_CHECKS, CHANNEL_PALETTE, CHANNEL_VERSION,
    CONTROLS, check, inspect_channel_review, inspect_plan, plan_digest,
)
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


def channel_review(episode="varginha-0001"):
    return {
        "policy": CHANNEL_VERSION, "episode_id": episode, "fps": 60, "frame_count": 32400,
        "palette": dict(CHANNEL_PALETTE), "review_export_sha256": "e"*64,
        "windows": [
            {"in_frame": a, "out_frame": b, "checks": {
                k: {"status": "PASS", "evidence_sha256": "f"*64} for k in CHANNEL_CHECKS
            }} for a, b in ((0, 16200), (16200, 32400))
        ],
    }


def record_bound_to(p, *, correct_score=True):
    record = fixture()
    timeline = next(row for row in record["receipts"] if row["stage"] == "timeline")
    timeline["evidence"].update(documentary_plan_sha256=plan_digest(p), narration_sha256="b"*64,
                                documentary_review_export_sha256="e"*64,
                                score_sha256=("c" if correct_score else "d")*64)
    prefix = sha(record["receipts"][0])
    for row in record["receipts"][1:]:
        row["input_sha256"] = prefix
        prefix = sha(row)
    return record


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
        p = plan()
        p["channel_review"] = channel_review()
        record = record_bound_to(p)
        valid = check(record, trusted_main=MAIN, trusted_intro=INTRO, documentary_plan=p)
        self.assertEqual((valid["status"], valid["next"]), ("HOLD", "reviewer"))
        changed = copy.deepcopy(p)
        changed["shots"][0]["cut_reason"] = "a different shot"
        self.assertEqual(check(record, trusted_main=MAIN, trusted_intro=INTRO,
                               documentary_plan=changed)["reason"], "documentary_plan_not_bound_to_timeline")

    def test_channel_review_accepts_new_case_without_enabling_runtime(self):
        r = inspect_channel_review(channel_review("outro-caso-0002"))
        self.assertEqual(r["status"], "COVERAGE_CHECKED")
        self.assertFalse(r["can_start_engine"] or r["can_render"] or r["can_publish"])

    def test_inherited_opening_and_end_cannot_be_skipped(self):
        for edge in ("first", "last"):
            with self.subTest(edge=edge):
                r = channel_review()
                if edge == "first":
                    r["windows"][0]["in_frame"] = 1
                else:
                    r["windows"][-1]["out_frame"] -= 1
                self.assertEqual(inspect_channel_review(r)["status"], "BLOCKED")

    def test_color_failure_holds_entire_cut_even_if_other_windows_pass(self):
        r = channel_review()
        r["windows"][0]["checks"]["brand_graphics"]["status"] = "FAIL"
        self.assertEqual(inspect_channel_review(r)["status"], "BLOCKED")
        r["windows"][0]["checks"]["brand_graphics"]["status"] = "PASS"
        r["palette"]["accent"] = "#DEB369"
        self.assertEqual(inspect_channel_review(r)["status"], "BLOCKED")

    def test_check_pass_without_evidence_is_not_enough(self):
        r = channel_review()
        del r["windows"][1]["checks"]["voice_and_music_continuity"]["evidence_sha256"]
        self.assertEqual(inspect_channel_review(r)["status"], "HOLD")

    def test_new_review_requires_full_channel_coverage_and_exact_score(self):
        p = plan()
        record = record_bound_to(p)
        r = check(record, trusted_main=MAIN, trusted_intro=INTRO, documentary_plan=p)
        self.assertEqual((r["status"], r["reason"]), ("HOLD", "channel_review_required"))
        p["channel_review"] = channel_review()
        record = record_bound_to(p, correct_score=False)
        r = check(record, trusted_main=MAIN, trusted_intro=INTRO, documentary_plan=p)
        self.assertEqual((r["status"], r["reason"]),
                         ("BLOCKED", "channel_review_or_score_not_bound_to_timeline"))

    def test_cannot_substitute_a_different_export_or_episode(self):
        p = plan()
        p["channel_review"] = channel_review("other-case-0002")
        r = check(record_bound_to(p), trusted_main=MAIN, trusted_intro=INTRO, documentary_plan=p)
        self.assertEqual((r["status"], r["reason"]), ("BLOCKED", "channel_review_not_ready"))
        p["channel_review"] = channel_review()
        p["channel_review"]["review_export_sha256"] = "9"*64
        r = check(record_bound_to(p), trusted_main=MAIN, trusted_intro=INTRO, documentary_plan=p)
        self.assertEqual((r["status"], r["reason"]),
                         ("BLOCKED", "channel_review_or_score_not_bound_to_timeline"))

    def test_used_asset_without_matching_canonical_rights_is_blocked(self):
        p = plan()
        p["channel_review"] = channel_review()
        p["assets"]["new"] = dict(p["assets"]["a"], sha256="8"*64)
        p["shots"][1]["asset_ids"] = ["new"]
        r = check(record_bound_to(p), trusted_main=MAIN, trusted_intro=INTRO, documentary_plan=p)
        self.assertEqual((r["status"], r["reason"]),
                         ("BLOCKED", "documentary_plan_asset_hash_mismatch"))
