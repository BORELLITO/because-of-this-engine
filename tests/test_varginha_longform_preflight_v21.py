"""Synthetic fixtures only; no episode rights or approvals inferred."""
import unittest

from production.longform_lane_guard_v1 import historical_surface_guard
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
                  lane_id="VARGINHA_LONGFORM_QWEN_V2",
                  voice_evidence=dict(profile="Qwen V2", artifact_class="NARRATION_MASTER",
                    provider="qwen3_tts_local", model="Qwen/Qwen3-TTS-12Hz-1.7B-Base", voice_id="fixture-qwen",
                    artifact_id="fixture-master", parameters={"temperature":0.7},
                    technical_probe={"sample_rate_hz":48000,"channels":1},
                    lane_id="VARGINHA_LONGFORM_QWEN_V2", script_sha256="a"*64,
                    audio_sha256="b"*64, codec="pcm_s16le", sample_rate_hz=48000,
                    channels=1, loudness_lufs=-16.0, peak_dbfs=-1.0,
                    duration_seconds=540.0, fallback_used=False,
                    reviewer_decision=dict(
                        reviewer_agent_id="qa_release_reviewer",
                        decision_version="voice-decision-v21",
                        profile="Qwen V2", audio_sha256="b"*64, script_sha256="a"*64,
                        pronunciation_targets=["Varginha"], decision="APROVADO",
                        decision_reason="All independent voice signals passed.",
                        evidence=dict(asr_consensus="PASS", phonetic_match="PASS",
                                      audio_quality="PASS", naturalness="PASS"),
                        fallback_used=False, human_review_required=False)),
                  main_commit=MAIN, block_id="B04", version="test",
                  branch="test/sample", blockers=[], frozen=dict(
                    lane_id="VARGINHA_LONGFORM_QWEN_V2", intro_sha256=INTRO, narration="Fixture only", script_version="test",
                    objective="test", approved_assets=[], credits=[], restrictions=[]))
    prefix = sha({k: record[k] for k in ("run_id", "episode_id", "engine", "flow",
                                  "language", "format", "lane_id", "main_commit", "block_id",
                                  "version", "branch", "frozen")})
    data = {stage: {key: "fixture" for key in fields} for stage, fields in STAGE_FIELDS.items()}
    data.update(facts={"claims":[{"classification":"TESTIMONY","claim":"fixture","source":"fixture"}]},
        selection={"asset_ids":["a"]}, rights={"assets":[{
        **dict.fromkeys(("origin","url","author","date","license","license_evidence","credit",
                        "format","resolution","narrative_fit","disclosure"),"fixture"),
        "id":"a","classification":"RECONSTITUIÇÃO DRAMATIZADA",
        "sha256":"2"*64,"duration_seconds":3,"reuse":"CLEAR",
        "lane_id":"VARGINHA_LONGFORM_QWEN_V2"}]},
        timeline={"timeline_sha256":"3"*64,"narration_sha256":"4"*64,"fallback_used":False},
        qa={"checks":dict.fromkeys(REVIEWS,"test evidence")},delivery={"package_sha256":"5"*64})
    record["receipts"] = []
    for stage in STAGES:
        row = dict(stage=stage, role=OWNERS[stage], producer=OWNERS[stage],
                   lane_id="VARGINHA_LONGFORM_QWEN_V2", input_sha256=prefix,
                   evidence=data[stage], status="TESTADO")
        record["receipts"].append(row)
        prefix = sha(row)
    return record


class LongformPreflight(unittest.TestCase):
    def test_complete_without_final_reviewer_is_hold(self):
        r = run(fixture())
        self.assertEqual((r["status"], r["next"]), ("HOLD", "reviewer"))
        self.assertFalse(r["can_publish"] or r["can_start_engine"])

    def test_reviewer_approval_closes_candidate_but_not_publication(self):
        record = fixture()
        candidate_sha256 = sha({"receipt_chain_sha256": sha(record["receipts"][-1]), "package_sha256": "5" * 64})
        record["final_reviewer_decision"] = dict(
            reviewer_agent_id="qa_release_reviewer",
            decision_version="longform-review-v21",
            candidate_sha256=candidate_sha256,
            decision="APROVADO",
            decision_reason="All longform gates and evidence passed independent review.",
            reviewed_stages=list(STAGES),
            evidence=dict.fromkeys(REVIEWS, "PASS"),
        )
        r = run(record)
        self.assertEqual((r["status"], r["next"]), ("APROVADO", "render_preparation_gate"))
        self.assertFalse(r["can_start_engine"] or r["can_publish"])

    def test_reviewer_approval_is_bound_to_candidate_hash(self):
        record = fixture()
        record["final_reviewer_decision"] = dict(
            reviewer_agent_id="qa_release_reviewer",
            decision_version="longform-review-v21",
            candidate_sha256="0" * 64,
            decision="APROVADO",
            decision_reason="All longform gates and evidence passed independent review.",
            reviewed_stages=list(STAGES),
            evidence=dict.fromkeys(REVIEWS, "PASS"),
        )
        self.assertEqual(run(record)["reason"], "reviewer_candidate_hash_mismatch")


    def test_final_hold_is_not_promoted_to_approval(self):
        record = fixture()
        candidate_sha256 = sha({"receipt_chain_sha256": sha(record["receipts"][-1]), "package_sha256": "5" * 64})
        record["final_reviewer_decision"] = dict(
            reviewer_agent_id="qa_release_reviewer",
            decision_version="longform-review-v21",
            candidate_sha256=candidate_sha256,
            decision="HOLD",
            decision_reason="Perceptual review remains incomplete.",
            reviewed_stages=list(STAGES),
            evidence=dict.fromkeys(REVIEWS, "PASS"),
        )
        self.assertEqual(run(record)["status"], "HOLD")

    def test_final_blocked_is_not_downgraded_to_hold(self):
        record = fixture()
        candidate_sha256 = sha({"receipt_chain_sha256": sha(record["receipts"][-1]), "package_sha256": "5" * 64})
        record["final_reviewer_decision"] = dict(
            reviewer_agent_id="qa_release_reviewer",
            decision_version="longform-review-v21",
            candidate_sha256=candidate_sha256,
            decision="BLOCKED",
            decision_reason="Reviewer capability gate failed.",
            reviewed_stages=list(STAGES),
            evidence=dict.fromkeys(REVIEWS, "PASS"),
        )
        self.assertEqual(run(record)["status"], "BLOCKED")

    def test_historical_runtime_guard_rejects_varginha(self):
        guarded = historical_surface_guard({"episode_id": "varginha-0001"})
        self.assertEqual(guarded["status"], "BLOCKED")
        self.assertEqual(guarded["reason"], "LONGFORM_LANE_ID_MISSING_OR_INVALID")
        guarded = historical_surface_guard({
            "episode_id": "varginha-0001",
            "lane_id": "VARGINHA_LONGFORM_QWEN_V2",
        })
        self.assertEqual(guarded["reason"], "LONGFORM_QWEN_V2_REQUIRES_LONGFORM_PREFLIGHT")
        historical = historical_surface_guard({"episode_id": "episode-005", "format": "short"})
        self.assertEqual(historical["status"], "PASS")

    def test_missing_parameters_and_cross_lane_provenance_block(self):
        record = fixture()
        del record["voice_evidence"]["parameters"]
        self.assertEqual(run(record)["reason"], "voice_master_receipt_incomplete")

        record = fixture()
        del record["voice_evidence"]["technical_probe"]
        self.assertEqual(run(record)["reason"], "voice_master_receipt_incomplete")

        record = fixture()
        record["voice_evidence"]["lane_id"] = "V21_HISTORICAL_COMPATIBILITY"
        self.assertEqual(run(record)["reason"], "voice_cross_lane_import")

        record = fixture()
        record["voice_evidence"]["provider"] = "gemini_tts"
        self.assertEqual(run(record)["reason"], "voice_identity_mismatch")

        record = fixture()
        record["voice_evidence"]["model"] = "legacy-model"
        self.assertEqual(run(record)["reason"], "voice_identity_mismatch")

        record = fixture()
        record["voice_evidence"]["voice_id"] = "Onyx"
        self.assertEqual(run(record)["reason"], "voice_cross_lane_import")

        record = fixture()
        record["receipts"][0]["lane_id"] = "V21_HISTORICAL_COMPATIBILITY"
        self.assertEqual(run(record)["reason"], "cross_lane_import")

        record = fixture()
        record["receipts"][STAGES.index("rights")]["evidence"]["assets"][0]["lane_id"] = "V21_HISTORICAL_COMPATIBILITY"
        self.assertEqual(run(record)["reason"], "rights_incomplete_or_reuse_blocked")

    def test_without_block_approval_stays_on_hold(self):
        record = fixture()
        record["blockers"] = ["awaiting creative review of preview"]
        self.assertEqual(run(record)["status"], "HOLD")

    def test_stale_main_and_wrong_intro(self):
        record = fixture()
        self.assertEqual(run(record, "a"*40)["status"], "NÃO VERIFICADO")
        record["frozen"]["intro_sha256"] = "0"*64
        self.assertEqual(run(record)["reason"], "intro_lock_missing_or_changed")

    def test_voice_receipt_is_fail_closed(self):
        record = fixture()
        record["voice_evidence"]["artifact_class"] = "REFERENCE_SAMPLE"
        record["voice_evidence"]["duration_seconds"] = 14.208
        self.assertEqual(run(record)["reason"], "voice_sample_not_master")
        record = fixture()
        record["voice_evidence"]["profile"] = "Onyx"
        self.assertEqual(run(record)["reason"], "wrong_voice_profile")
        record = fixture()
        del record["voice_evidence"]
        self.assertEqual(run(record)["reason"], "voice_master_receipt_required")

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
