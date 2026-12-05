"""Scoped V2.1 contract for the Varginha Qwen V2 longform lane.

This module defines the lane contract only. It never downloads models, calls
TTS, changes clips, renders media, publishes, or approves production.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Mapping

from production.copilot_analysis_agents_v1 import AGENT_ARTIFACTS, AGENT_ORDER, TOKEN_BUDGETS


EPISODE_ID = "varginha-0001"
ENGINE_VERSION = "2.1"
LANE_ID = "varginha-longform-qwen-v2"
VOICE_PROFILE = "Qwen V2"
PROVIDER = "qwen3_tts_local"
MODEL_ID = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
MODEL_REVISION = "fd4b254389122332181a7c3db7f27e918eec64e3"
FORMAT = "longform"
SCOPE = "longform_documentary_16x9"
LANGUAGE = "en-US"
ASPECT_RATIO = "16:9"
CANVAS = {"width": 1920, "height": 1080, "fps": 24, "aspect_ratio": ASPECT_RATIO}
DURATION_MIN_SECONDS = 480
DURATION_TARGET_SECONDS = 540
DURATION_MAX_SECONDS = 600
ALLOWED_STATUSES = {"IMPLEMENTADO", "TESTADO", "VALIDADO", "APROVADO", "HOLD", "BLOCKED", "NÃO VERIFICADO"}

AGENT_RESPONSIBILITIES = {
    "research_analyst": ("case_brief_and_primary_sources", "claims_sources_contradictions_and_open_questions"),
    "factual_reviewer": ("research_card", "fact_claim_hypothesis_and_uncertainty_labels"),
    "story_editorial_agent": ("factual_receipt", "hook_progression_revelation_and_final_question"),
    "rights_provenance_agent": ("script_candidate_and_asset_candidates", "license_provenance_disclosure_and_reuse_status"),
    "visual_continuity_agent": ("script_candidate_and_rights_ledger", "shot_contracts_continuity_and_no_generic_fill"),
    "timeline_caption_agent": ("script_candidate_visual_map_and_narration_master", "16x9_timing_captions_safe_area_and_audio_binding"),
    "qa_release_reviewer": ("all_previous_receipts", "independent_factual_visual_audio_rights_and_release_qa"),
    "delivery_agent": ("qa_receipt_and_all_hashes", "immutable_delivery_bundle_without_publication"),
}


def canonical_sha256(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def locked_contract() -> dict[str, Any]:
    return {
        "episode_id": EPISODE_ID,
        "engine_version": ENGINE_VERSION,
        "lane_id": LANE_ID,
        "voice_profile": VOICE_PROFILE,
        "provider": PROVIDER,
        "model_id": MODEL_ID,
        "model_revision": MODEL_REVISION,
        "format": FORMAT,
        "scope": SCOPE,
        "language": LANGUAGE,
        "canvas": dict(CANVAS),
        "duration_min_seconds": DURATION_MIN_SECONDS,
        "duration_target_seconds": DURATION_TARGET_SECONDS,
        "duration_max_seconds": DURATION_MAX_SECONDS,
        "fallback_allowed": False,
        "production_enablement": False,
        "publication_enablement": False,
        "execution": {
            "engine": "Engine V2.1",
            "queue": "because-of-this-canonical-engine",
            "mode": "GLOBAL_SINGLE_CANONICAL_ENGINE",
            "parallel": False,
            "max_mutating_subagents": 1,
        },
    }


def build_agent_plan(contract_revision: str) -> list[dict[str, Any]]:
    plan = []
    previous_output = contract_revision
    for order, agent_id in enumerate(AGENT_ORDER, start=1):
        artifact, domain = AGENT_ARTIFACTS[agent_id]
        input_name, decision = AGENT_RESPONSIBILITIES[agent_id]
        plan.append({
            "order": order,
            "agent_id": agent_id,
            "approval_domain": domain,
            "expected_artifact": artifact,
            "responsibility": decision,
            "input": input_name,
            "input_revision": previous_output,
            "token_budget": TOKEN_BUDGETS[agent_id],
            "parallel": False,
            "can_start_engine": False,
            "can_call_tts": False,
            "can_render": False,
            "can_publish": False,
        })
        previous_output = f"output:{agent_id}"
    return plan


def _is_hash(value: Any) -> bool:
    return isinstance(value, str) and bool(re.fullmatch(r"[a-f0-9]{64}", value))


def validate_record(record: Mapping[str, Any], *, repo_root: Path | None = None,
                    episode_root: Path | None = None) -> dict[str, Any]:
    failures: list[str] = []
    holds: list[str] = []
    locked = locked_contract()
    for key, expected in locked.items():
        if key == "execution":
            continue
        if record.get(key) != expected:
            failures.append(f"{key} must equal locked Varginha value")
    execution = record.get("execution")
    if not isinstance(execution, Mapping):
        failures.append("execution contract is required")
    else:
        for key, expected in locked["execution"].items():
            if execution.get(key) != expected:
                failures.append(f"execution.{key} must equal locked V2.1 serial value")
    if record.get("status") not in ALLOWED_STATUSES:
        failures.append("record.status is not a permitted project status")
    if record.get("production_started") is not False:
        failures.append("production_started must remain false")
    if record.get("selected_for_production") is not False:
        failures.append("selected_for_production must remain false")
    if record.get("fallback_used") is not False:
        failures.append("fallback_used must remain false")

    script = record.get("script")
    if not isinstance(script, Mapping) or not script.get("path"):
        holds.append("canonical V4.2 script path and hash are required")
    elif not _is_hash(script.get("sha256")):
        holds.append("canonical script SHA-256 is required")

    voice = record.get("voice_evidence")
    if not isinstance(voice, Mapping):
        holds.append("Qwen V2 NARRATION_MASTER receipt is required")
    else:
        if voice.get("profile") != VOICE_PROFILE or voice.get("provider") != PROVIDER:
            failures.append("voice evidence is not the locked Qwen V2 profile")
        if voice.get("artifact_class") != "NARRATION_MASTER":
            holds.append("voice evidence must be artifact_class=NARRATION_MASTER")
        if not _is_hash(voice.get("script_sha256")) or not _is_hash(voice.get("audio_sha256")):
            holds.append("voice evidence needs script and audio hashes")
        duration = voice.get("duration_seconds")
        if not isinstance(duration, (int, float)) or isinstance(duration, bool) or not DURATION_MIN_SECONDS <= duration <= DURATION_MAX_SECONDS:
            holds.append("voice master duration must be between 480 and 600 seconds")
        if voice.get("fallback_used") is not False:
            failures.append("voice fallback is forbidden")

    visual_manifest = record.get("visual_manifest")
    if not isinstance(visual_manifest, str) or not visual_manifest:
        holds.append("Varginha visual scene manifest is required")
    elif episode_root is not None and not (episode_root / visual_manifest).is_file():
        holds.append(f"visual manifest is not present:{visual_manifest}")
    architecture = record.get("story_architecture")
    if not isinstance(architecture, str) or not architecture:
        holds.append("Varginha story architecture is required")
    elif episode_root is not None and not (episode_root / architecture).is_file():
        holds.append(f"story architecture is not present:{architecture}")

    receipts = record.get("agent_receipts")
    if not isinstance(receipts, list):
        holds.append("eight sequential agent receipts are required")
    elif len(receipts) != len(AGENT_ORDER):
        holds.append(f"eight sequential agent receipts are required; found {len(receipts)}")
    else:
        for expected_order, (expected_agent, receipt) in enumerate(zip(AGENT_ORDER, receipts), start=1):
            if not isinstance(receipt, Mapping):
                failures.append(f"agent receipt {expected_order} is not an object")
                continue
            if receipt.get("order") != expected_order or receipt.get("agent_id") != expected_agent:
                failures.append(f"agent receipt order drift at {expected_order}")
            if receipt.get("status") != "TESTADO":
                holds.append(f"agent receipt not TESTADO:{expected_agent}")
            if not _is_hash(receipt.get("output_sha256")):
                holds.append(f"agent receipt output hash missing:{expected_agent}")
    contract_revision = canonical_sha256(locked)
    return {
        "status": "BLOCKED" if failures else ("HOLD" if holds else "TESTADO"),
        "lane_id": LANE_ID,
        "episode_id": EPISODE_ID,
        "contract_revision": contract_revision,
        "failures": failures,
        "holds": holds,
        "production_enablement": False,
        "publication_enablement": False,
        "tts_called": False,
        "render_called": False,
        "parallel": False,
        "next_action": "resolve:" + ",".join(failures + holds) if failures or holds else "human_owner_review",
    }
