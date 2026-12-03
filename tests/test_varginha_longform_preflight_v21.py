"""Synthetic fixtures only; no episode rights or approvals inferred."""
import unittest

from production.varginha_longform_preflight_v21 import (
    OWNERS, REVIEWS, STAGES, STAGE_FIELDS, check, sha,
)

MAIN = "f" * 40
INTRO = "1" * 64


def run(record, main=MAIN):
    return check(record, trusted_main=main, trusted_intro=INTRO)


def fixture():
    record = dict(run_id="test", episode_id="varginha-0001", engine="2.1",
                  flow="Qwen V2", language="en-US", format="longform",
                  main_commit=MAIN, block_id="B04", version="test",
                  branch="test/sample", blockers=[], frozen=dict(
                    intro_sha256=INTRO, narration="Fixture only", script_version="test",
                    objective="test", approved_assets=[], credits=[], restrictions=[]))
    prefix = sha({k:v for k,v in record.items() if k != "blockers"})
    data = {stage: {key: "fixture" for key in fields} for stage, fields in STAGE_FIELDS.items()}
    data.update(facts={"claims":[{"classification":"TESTIMONY","claim":"fixture","source":"fixture"}]},
        selection={"asset_ids":["a"]}, rights={"assets":[{
        **dict.fromkeys(("origin","url","author","date","license","license_evidence","credit",
                        "format","resolution","narrative_fit","disclosure"),"fixture"),
        "id":"a","classification":"RECONSTITUIÇÃO DRAMATIZADA",
        "sha256":"2"*64,"duration_seconds":3,"reuse":"CLEAR"}]},
        timeline={"timeline_sha256":"3"*64,"narration_sha256":"4"*64,"fallback_used":False,
          "assembly_review":{"mode":"ASSEMBLED_CONTINUITY", "export_sha256":"6"*64,
          "timeline_fps":"24/1", "export_fps":"24/1", "unresolved":[],
          "cadence_checked":True, "full_playback_checked":True, "voice_checked":True,
          "editorial_purpose":"fixture", "seams":[{"before_frame":18,"seam_frame":24,"after_frame":32,
          "planned":"TRANSITION","observed":"TRANSITION","reason":"fixture","visual_evidence":"fixture",
          "audio_evidence":"fixture","motion_checked":True,"text_checked":True}]}},
        qa={"checks":dict.fromkeys(REVIEWS,"test evidence"),"reviewed_export_sha256":"6"*64},delivery={"package_sha256":"5"*64})
    record["receipts"] = []
    for stage in STAGES:
        row = dict(stage=stage, role=OWNERS[stage], producer=OWNERS[stage],
                   input_sha256=prefix, evidence=data[stage], status="TESTADO")
        record["receipts"].append(row)
        prefix = sha(row)
    return record


class LongformPreflight(unittest.TestCase):
    def test_complete_is_not_approval(self):
        r = run(fixture())
        self.assertEqual((r["status"], r["next"]), ("TESTADO", "human_review"))
        self.assertFalse(r["can_publish"] or r["can_start_engine"])

    def test_without_block_approval_stays_on_hold(self):
        record = fixture()
        record["blockers"] = ["awaiting creative review of preview"]
        self.assertEqual(run(record)["status"], "HOLD")

    def test_stale_main_and_wrong_intro(self):
        record = fixture()
        self.assertEqual(run(record, "a"*40)["status"], "NÃO VERIFICADO")
        record["frozen"]["intro_sha256"] = "0"*64
        self.assertEqual(run(record)["reason"], "intro_lock_missing_or_changed")

    def test_short_and_historical_episode_rejected(self):
        for key, value in (("format", "short"), ("flow", "Charon"), ("episode_id", "episode-001")):
            record = fixture()
            record[key] = value
            self.assertEqual(run(record)["status"], "BLOCKED")

    def test_out_of_order_or_mutated_upstream(self):
        a = fixture()
        a["receipts"][0]["evidence"]["source_register"] = "changed"
        self.assertEqual(run(a)["status"], "BLOCKED")
        a["receipts"].reverse()
        self.assertEqual(run(a)["status"], "BLOCKED")

    def test_facts_rights_audio_and_independent_qa(self):
        for stage, change, reason in (
                ("facts", {"claims":[]}, "unclassified_or_unsourced_claim"),
                ("rights", {"assets":[]}, "rights_do_not_cover_selection"),
                ("timeline", {"fallback_used":True}, "timeline_or_audio_not_validated"),
                ("qa", {"checks":{}}, "missing_qa_evidence")):
            a = fixture()
            a["receipts"][STAGES.index(stage)]["evidence"].update(change)
            self.assertEqual(run(a)["reason"], reason)
        a = fixture()
        a["receipts"][STAGES.index("qa")]["producer"] = OWNERS["narrative"]
        self.assertEqual(run(a)["reason"], "qa_not_independent")

    def test_missing_disclosure(self):
        a = fixture()
        a["receipts"][STAGES.index("rights")]["evidence"]["assets"][0]["disclosure"] = "NONE"
        self.assertEqual(run(a)["reason"], "rights_incomplete_or_reuse_blocked")

    def test_assembly_is_required_and_fps_must_match(self):
        for key, value in (("mode","ISOLATED"),("export_fps","60/1"),("unresolved",["freeze"]),
                           ("full_playback_checked",False),("seams",[])):
            a=fixture()
            review=a["receipts"][STAGES.index("timeline")]["evidence"]["assembly_review"]
            review[key]=value
            self.assertEqual(run(a)["reason"],"assembly_continuity_not_validated")

    def test_unexpected_cut_or_window_without_context_blocks(self):
        for key,value in (("observed","CUT"),("before_frame",24),("audio_evidence","")):
            a=fixture()
            review=a["receipts"][STAGES.index("timeline")]["evidence"]["assembly_review"]
            review["seams"][0][key]=value
            self.assertEqual(run(a)["reason"],"assembly_continuity_not_validated")

    def test_qa_cannot_validate_a_different_export(self):
        a=fixture()
        a["receipts"][STAGES.index("qa")]["evidence"]["reviewed_export_sha256"]="7"*64
        self.assertEqual(run(a)["reason"],"qa_export_mismatch")
