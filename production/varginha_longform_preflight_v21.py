"""Read-only, long-form block preflight for the canonical Engine V2.1."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from math import isfinite

from production.copilot_analysis_agents_v1 import AGENT_ORDER
from production.voice_decision_gate_v21 import validate_voice_decision

STAGES = ("research", "facts", "narrative", "scene", "art", "photography",
          "selection", "rights", "timeline", "qa", "delivery")
# Rights is a review after visual selection, not a second role or engine.
OWNERS = dict(zip(STAGES, (AGENT_ORDER[i] for i in (0,1,2,4,4,4,4,3,5,6,7))))
REVIEWS = ("facts", "narrative", "scene", "art_photography", "rights",
           "continuity", "audio", "captions", "technical", "asset_reuse")
KINDS = ("ARQUIVO REAL", "RECONSTITUIÇÃO DRAMATIZADA",
         "CONTEXTO GEOGRÁFICO", "VISUAL INTERPRETATIVO")
STAGE_FIELDS = {
    "research": ("source_register",), "narrative": ("decision", "show", "exclude", "certainty"),
    "scene": ("action", "progression", "continuity"),
    "art": ("period", "world", "palette"), "photography": ("camera", "light", "movement"),
}
FACT_CLASSES = ("FACT", "TESTIMONY", "ALLEGATION", "HYPOTHESIS", "CONTRADICTION", "GAP")
VOICE_PROFILE = "Qwen V2"
LONGFORM_LANE_ID = "VARGINHA_LONGFORM_QWEN_V2"
QWEN_PROVIDER = "qwen3_tts_local"
QWEN_MODEL = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
FORBIDDEN_HISTORICAL_VOICE_IDS = frozenset({"charon", "onyx", "sharon"})
VOICE_REQUIRED_FIELDS = (
    "provider", "model", "voice_id", "artifact_id", "parameters", "technical_probe",
    "script_sha256", "audio_sha256", "codec",
)

FINAL_REVIEWER_ID = "qa_release_reviewer"
FINAL_REVIEW_DECISION_VERSION = "longform-review-v21"
FINAL_REVIEW_DECISIONS = {"APROVADO", "HOLD", "BLOCKED"}


def validate_final_reviewer_decision(value, candidate_sha256):
    """Require the canonical reviewer to close the complete longform candidate."""
    if not isinstance(value, dict):
        return "HOLD", "reviewer_decision_required"
    if value.get("reviewer_agent_id") != FINAL_REVIEWER_ID:
        return "BLOCKED", "reviewer_decision_wrong_reviewer"
    if value.get("decision_version") != FINAL_REVIEW_DECISION_VERSION:
        return "BLOCKED", "reviewer_decision_version_mismatch"
    if value.get("candidate_sha256") != candidate_sha256 or not is_hash(value.get("candidate_sha256")):
        return "BLOCKED", "reviewer_candidate_hash_mismatch"
    decision = value.get("decision")
    if decision not in FINAL_REVIEW_DECISIONS:
        return "BLOCKED", "reviewer_decision_unknown"
    if decision == "BLOCKED":
        return "BLOCKED", "reviewer_decision_blocked"
    if not label(value.get("decision_reason")):
        return "HOLD", "reviewer_decision_reason_missing"
    if value.get("reviewed_stages") != list(STAGES):
        return "HOLD", "reviewer_stage_coverage_incomplete"
    evidence = value.get("evidence")
    if not isinstance(evidence, dict):
        return "HOLD", "reviewer_evidence_missing"
    statuses = [evidence.get(key) for key in REVIEWS]
    if "BLOCKED" in statuses:
        return "BLOCKED", "reviewer_evidence_blocked"
    if any(status != "PASS" for status in statuses):
        return "HOLD", "reviewer_evidence_incomplete"
    if value["decision"] != "APROVADO":
        return "HOLD", "reviewer_decision_not_approved"
    return None, None


def validate_voice_evidence(value):
    """Fail closed unless a full Qwen V2 narration master receipt is present."""
    if not isinstance(value, dict):
        return "HOLD", "voice_master_receipt_required"
    if value.get("profile") != VOICE_PROFILE:
        return "BLOCKED", "wrong_voice_profile"
    if value.get("artifact_class") != "NARRATION_MASTER":
        return "BLOCKED", "voice_sample_not_master"
    if value.get("lane_id") != LONGFORM_LANE_ID:
        return "BLOCKED", "voice_cross_lane_import"
    if value.get("provider") != QWEN_PROVIDER or value.get("model") != QWEN_MODEL:
        return "BLOCKED", "voice_identity_mismatch"
    if str(value.get("voice_id", "")).strip().casefold() in FORBIDDEN_HISTORICAL_VOICE_IDS:
        return "BLOCKED", "voice_cross_lane_import"
    for key in VOICE_REQUIRED_FIELDS:
        present = (
            isinstance(value.get(key), dict) and bool(value.get(key))
            if key in {"parameters", "technical_probe"}
            else label(value.get(key))
        )
        if not present:
            return "HOLD", "voice_master_receipt_incomplete"
    if not is_hash(value.get("script_sha256")) or not is_hash(value.get("audio_sha256")):
        return "HOLD", "voice_master_hash_missing"
    duration = value.get("duration_seconds")
    if (not isinstance(duration, (int, float)) or isinstance(duration, bool)
            or not isfinite(duration)):
        return "HOLD", "voice_master_duration_missing"
    if not 480 <= duration <= 600:
        return "HOLD", "voice_duration_outside_target"
    if value.get("fallback_used") is not False:
        return "BLOCKED", "voice_fallback_forbidden"
    for key in ("sample_rate_hz", "channels"):
        number = value.get(key)
        if (not isinstance(number, (int, float)) or isinstance(number, bool)
                or not isfinite(number) or number <= 0):
            return "HOLD", "voice_audio_probe_incomplete"
    for key in ("loudness_lufs", "peak_dbfs"):
        number = value.get(key)
        if (not isinstance(number, (int, float)) or isinstance(number, bool)
                or not isfinite(number)):
            return "HOLD", "voice_audio_probe_incomplete"
    return None, None



def sha(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def is_hash(value):
    return isinstance(value, str) and re.fullmatch(r"[a-f0-9]{64}", value) is not None


def label(value):
    return isinstance(value, str) and bool(value.strip())


def check(record, *, trusted_main, trusted_intro):
    """Check recorded evidence references; does not authenticate witnesses or approval."""
    done = []

    def result(status, reason, next_step):
        return {"status": status, "reason": reason, "next": next_step,
                "verified_stages": done, "can_start_engine": False, "can_publish": False}

    if not isinstance(record, dict):
        return result("BLOCKED", "invalid_record", "initialization")
    if (record.get("lane_id") != LONGFORM_LANE_ID):
        return result("BLOCKED", "cross_lane_import", "initialization")
    if (record.get("episode_id"), record.get("engine"), record.get("flow"),
        record.get("language"), record.get("format")) != (
            "varginha-0001", "2.1", "Qwen V2", "en-US", "longform"):
        return result("BLOCKED", "wrong_lane_or_format", "initialization")
    if (not isinstance(trusted_main, str) or not re.fullmatch(r"[a-f0-9]{40}", trusted_main)
            or record.get("main_commit") != trusted_main or not is_hash(trusted_intro)):
        return result("NÃO VERIFICADO", "missing_or_stale_authority", "initialization")
    if any(not label(record.get(key)) for key in ("run_id", "block_id", "version", "branch")):
        return result("NÃO VERIFICADO", "missing_run_identity", "initialization")
    if not re.fullmatch(r"B[0-9]{2,}", record["block_id"]) or record["branch"] == "main":
        return result("BLOCKED", "invalid_block_or_branch", "initialization")
    if record.get("blockers") != []:
        return result("HOLD", "resolve_blockers", "initialization")
    voice_evidence = record.get("voice_evidence")
    voice_status, voice_reason = validate_voice_evidence(voice_evidence)
    if voice_reason:
        return result(voice_status, voice_reason, "voice")
    voice_decision = voice_evidence.get("reviewer_decision") if isinstance(voice_evidence, dict) else None
    decision_status, decision_reason = validate_voice_decision(
        voice_decision,
        audio_sha256=voice_evidence.get("audio_sha256", "") if isinstance(voice_evidence, dict) else "",
    )
    if decision_reason:
        return result(decision_status, decision_reason, "voice_review")
    frozen = record.get("frozen")
    if not isinstance(frozen, dict) or frozen.get("lane_id") != LONGFORM_LANE_ID:
        return result("BLOCKED", "cross_lane_import", "freeze")
    if frozen.get("intro_sha256") != trusted_intro:
        return result("HOLD", "intro_lock_missing_or_changed", "freeze")
    if any(not label(frozen.get(k)) for k in ("narration", "script_version", "objective")):
        return result("HOLD", "missing_frozen_input", "freeze")
    if any(not isinstance(frozen.get(k), list) for k in ("approved_assets", "credits", "restrictions")):
        return result("HOLD", "missing_frozen_input", "freeze")
    receipts = record.get("receipts", [])
    if not isinstance(receipts, list) or len(receipts) > len(STAGES):
        return result("BLOCKED", "invalid_receipts", "review")
    prefix = sha({k: record[k] for k in ("run_id", "episode_id", "engine", "flow", "language",
                  "format", "lane_id", "main_commit", "block_id", "version", "branch", "frozen")})
    producer_ids = set()
    selected = set()
    for i, stage in enumerate(STAGES):
        if i == len(receipts):
            return result("HOLD", "missing_stage_evidence", stage)
        receipt = receipts[i]
        if not isinstance(receipt, dict) or receipt.get("lane_id") != LONGFORM_LANE_ID:
            return result("BLOCKED", "cross_lane_import", stage)
        if (receipt.get("stage"), receipt.get("role"),
                receipt.get("input_sha256")) != (stage, OWNERS[stage], prefix):
            return result("BLOCKED", "out_of_order_or_stale_receipt", stage)
        producer = receipt.get("producer")
        evidence = receipt.get("evidence")
        if not label(producer) or not isinstance(evidence, dict) or not evidence:
            return result("HOLD", "missing_producer_or_evidence", stage)
        if receipt.get("status") != "TESTADO":
            return result("HOLD", "unverified_receipt", stage)
        if any(not label(evidence.get(k)) for k in STAGE_FIELDS.get(stage, ())):
            return result("HOLD", "stage_evidence_incomplete", stage)
        if stage == "facts":
            claims = evidence.get("claims")
            if not isinstance(claims, list) or not claims or any(
                    not isinstance(x, dict) or x.get("classification") not in FACT_CLASSES
                    or not label(x.get("claim")) or not label(x.get("source"))
                    for x in claims):
                return result("HOLD", "unclassified_or_unsourced_claim", stage)
        if stage == "selection":
            candidates = evidence.get("asset_ids")
            if not isinstance(candidates, list) or not candidates or not all(map(label, candidates)):
                return result("HOLD", "no_suitable_visual", stage)
            if len(set(candidates)) != len(candidates):
                return result("HOLD", "duplicate_asset_ids", stage)
            selected = set(candidates)
        if stage == "rights":
            assets = evidence.get("assets")
            if not isinstance(assets, list) or any(not isinstance(x, dict)
                    or x.get("lane_id") != LONGFORM_LANE_ID
                    or not all(label(x.get(k)) for k in ("id", "origin", "url", "author",
                        "date", "license", "license_evidence", "credit", "format",
                        "resolution", "narrative_fit", "disclosure"))
                    or not is_hash(x.get("sha256")) or x.get("classification") not in KINDS
                    or not isinstance(x.get("duration_seconds"), (int, float))
                    or isinstance(x["duration_seconds"], bool) or not isfinite(x["duration_seconds"])
                    or x["duration_seconds"] < 0
                    or x.get("reuse") != "CLEAR"
                    or (x["classification"] == KINDS[1] and x["disclosure"] == "NONE") for x in assets):
                return result("HOLD", "rights_incomplete_or_reuse_blocked", stage)
            if {x["id"] for x in assets} != selected or len(assets) != len(selected):
                return result("HOLD", "rights_do_not_cover_selection", stage)
            if len({x["sha256"] for x in assets}) != len(assets):
                return result("HOLD", "duplicate_asset_hash", stage)
        if stage == "timeline":
            if (not is_hash(evidence.get("timeline_sha256"))
                    or not is_hash(evidence.get("narration_sha256"))
                    or evidence.get("fallback_used") is not False):
                return result("HOLD", "timeline_or_audio_not_validated", stage)
        if stage == "qa":
            if producer in producer_ids:
                return result("HOLD", "qa_not_independent", stage)
            checks = evidence.get("checks")
            if not isinstance(checks, dict) or not all(label(checks.get(k)) for k in REVIEWS):
                return result("HOLD", "missing_qa_evidence", stage)
        if stage == "delivery" and not is_hash(evidence.get("package_sha256")):
            return result("HOLD", "missing_package_hash", stage)
        producer_ids.add(producer)
        prefix = sha(receipt)
        done.append(stage)
    receipt_chain_sha256 = prefix
    package_sha256 = receipts[-1]["evidence"]["package_sha256"]
    candidate_sha256 = sha({
        "receipt_chain_sha256": receipt_chain_sha256,
        "package_sha256": package_sha256,
    })
    reviewer_status, reviewer_reason = validate_final_reviewer_decision(
        record.get("final_reviewer_decision"), candidate_sha256
    )
    if reviewer_reason:
        report = result(reviewer_status, reviewer_reason, "reviewer")
        report["review_candidate_sha256"] = candidate_sha256
        return report
    report = result("APROVADO", "reviewer_approved_candidate", "render_preparation_gate")
    report["review_candidate_sha256"] = candidate_sha256
    return report


def reject_constant(value):
    raise ValueError(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--main-sha", required=True)
    parser.add_argument("--intro-sha256", required=True)
    args = parser.parse_args()
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"),
                            parse_constant=reject_constant)
        report = check(record, trusted_main=args.main_sha, trusted_intro=args.intro_sha256)
    except (OSError, ValueError):
        report = {"status": "BLOCKED", "reason": "invalid_record",
                  "can_start_engine": False, "can_publish": False}
    print(json.dumps(report, ensure_ascii=False))
    return 0 if report["status"] in {"TESTADO", "APROVADO"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
