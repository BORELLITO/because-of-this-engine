"""Fail-closed boundary between the Varginha longform candidate and the historical short lane.

The historical V2.1 renderer/TTS contract remains intact for regression and
preview compatibility. This boundary prevents a Varginha/Qwen longform
record from being interpreted by that Gemini/Charon surface.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

LONGFORM_EPISODE_ID = "varginha-0001"
LONGFORM_FLOW = "Qwen V2"
LONGFORM_FORMAT = "longform"


def is_varginha_longform_candidate(value: Mapping[str, Any]) -> bool:
    """Return True only for the explicit current Varginha longform lane."""
    episode_id = value.get("episode_id") or value.get("episode")
    flow = value.get("flow") or value.get("creative_flow")
    format_name = value.get("format") or value.get("mode")
    if episode_id == LONGFORM_EPISODE_ID:
        return True
    return (
        flow == LONGFORM_FLOW
        and format_name in {LONGFORM_FORMAT, "READ_ONLY_LONGFORM_PREFLIGHT"}
    )


def historical_surface_guard(value: Mapping[str, Any]) -> dict[str, Any]:
    """Describe whether the historical short surface may accept the record."""
    if is_varginha_longform_candidate(value):
        lane_id = value.get("lane_id")
        reason = (
            "LONGFORM_LANE_ID_MISSING_OR_INVALID"
            if lane_id != "VARGINHA_LONGFORM_QWEN_V2"
            else "LONGFORM_QWEN_V2_REQUIRES_LONGFORM_PREFLIGHT"
        )
        return {
            "status": "BLOCKED",
            "reason": reason,
            "historical_surface": "V21_HISTORICAL_COMPATIBILITY",
            "candidate_lane": "VARGINHA_LONGFORM_QWEN_V2",
            "lane_id_verified": lane_id == "VARGINHA_LONGFORM_QWEN_V2",
            "execution": "NOT_RUN",
            "tts": "NOT_RUN",
            "render": "NOT_RUN",
            "publication": "NOT_RUN",
        }
    return {
        "status": "PASS",
        "reason": "HISTORICAL_COMPATIBILITY_RECORD",
        "historical_surface": "V21_HISTORICAL_COMPATIBILITY",
        "execution": "NOT_RUN",
        "tts": "NOT_RUN",
        "render": "NOT_RUN",
        "publication": "NOT_RUN",
    }
