"""Fail-closed voice decision contract for the canonical QA reviewer.

This module does not synthesize, decode, or replace audio. It validates the
decision receipt produced by qa_release_reviewer after the audio-evidence
adapters have run. Approval requires explicit multi-signal PASS evidence;
ambiguity remains HOLD and any hard failure remains BLOCKED.
"""
from __future__ import annotations

import re
from typing import Any

REVIEWER_AGENT = "qa_release_reviewer"
DECISION_VERSION = "voice-decision-v21"
PROFILE = "Qwen V2"
SIGNALS = ("asr_consensus", "phonetic_match", "audio_quality", "naturalness")
SIGNAL_STATUSES = {"PASS", "HOLD", "BLOCKED"}
DECISIONS = {"APROVADO", "HOLD", "BLOCKED"}


def _label(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _hash(value: Any) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[a-f0-9]{64}", value) is not None


def validate_voice_decision(
    value: Any,
    *,
    audio_sha256: str,
) -> tuple[str | None, str | None]:
    """Validate a reviewer-owned voice decision.

    Returns (None, None) only for a defensible approval. The returned
    status is suitable for the longform preflight: HOLD for missing or
    inconclusive evidence, BLOCKED for identity, integrity, fallback, or hard
    signal failures.
    """
    if not isinstance(value, dict):
        return "HOLD", "voice_reviewer_decision_required"

    if value.get("reviewer_agent_id") != REVIEWER_AGENT:
        return "BLOCKED", "voice_decision_wrong_reviewer"
    if value.get("decision_version") != DECISION_VERSION:
        return "BLOCKED", "voice_decision_version_mismatch"
    if value.get("profile") != PROFILE:
        return "BLOCKED", "voice_decision_wrong_profile"
    if value.get("audio_sha256") != audio_sha256 or not _hash(value.get("audio_sha256")):
        return "BLOCKED", "voice_decision_audio_hash_mismatch"
    if value.get("fallback_used") is not False:
        return "BLOCKED", "voice_decision_fallback_forbidden"
    if not _hash(value.get("script_sha256")):
        return "HOLD", "voice_decision_script_hash_missing"
    if not _label(value.get("decision_reason")):
        return "HOLD", "voice_decision_reason_missing"

    targets = value.get("pronunciation_targets")
    if (not isinstance(targets, list) or not targets
            or any(not _label(item) for item in targets)):
        return "HOLD", "voice_decision_pronunciation_targets_missing"

    evidence = value.get("evidence")
    if not isinstance(evidence, dict):
        return "HOLD", "voice_decision_evidence_missing"

    statuses: list[str] = []
    for signal in SIGNALS:
        status = evidence.get(signal)
        if status not in SIGNAL_STATUSES:
            return "HOLD", f"voice_decision_signal_missing:{signal}"
        statuses.append(status)

    decision = value.get("decision")
    if decision not in DECISIONS:
        return "BLOCKED", "voice_decision_unknown"

    if "BLOCKED" in statuses:
        if decision != "BLOCKED":
            return "BLOCKED", "voice_decision_understates_failure"
        return "BLOCKED", "voice_reviewer_blocked"

    if "HOLD" in statuses:
        if decision == "APROVADO":
            return "HOLD", "voice_decision_overstates_ambiguity"
        return "HOLD", "voice_reviewer_hold"

    if decision != "APROVADO":
        return "HOLD", "voice_decision_does_not_close_pass_signals"
    if value.get("human_review_required") is not False:
        return "HOLD", "voice_decision_still_requires_human_review"

    return None, None
