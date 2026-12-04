"""Offline, fail-closed preflight for the Varginha Onyx candidate.

This module deliberately does not call OpenAI, read credentials, synthesize
audio, choose a fallback, or modify the canonical V2.1 runtime. It only builds
an auditable sentence-preserving segment plan for a future, separately
authorized adapter.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any


MAX_INPUT_CHARACTERS = 4096
PROVIDER = "openai_speech"
VOICE = "onyx"
LANGUAGE_CODE = "en-US"


class OnyxPreflightError(ValueError):
    """Raised when the offline plan cannot preserve the input safely."""


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _sentence_parts(text: str) -> list[str]:
    """Return sentence-sized slices whose concatenation is byte-identical."""
    if not text:
        return []
    parts: list[str] = []
    start = 0
    boundary = re.compile(r"[.!?](?:[\"’”']?)(?=\s+|$)")
    for match in boundary.finditer(text):
        end = match.end()
        while end < len(text) and text[end].isspace():
            end += 1
        parts.append(text[start:end])
        start = end
    if start < len(text):
        parts.append(text[start:])
    return parts


def build_plan(
    text: str,
    *,
    model: str | None = None,
    max_characters: int = MAX_INPUT_CHARACTERS,
    provider: str = PROVIDER,
    voice: str = VOICE,
    language_code: str = LANGUAGE_CODE,
    fallback: str | None = None,
) -> dict[str, Any]:
    """Build a blocked, auditable segment plan without any provider call."""
    if not isinstance(text, str) or not text.strip():
        raise OnyxPreflightError("spoken text must be a non-empty string")
    if max_characters <= 0:
        raise OnyxPreflightError("max_characters must be positive")
    if provider != PROVIDER:
        raise OnyxPreflightError("provider mismatch: Onyx plan requires openai_speech")
    if voice != VOICE:
        raise OnyxPreflightError("voice mismatch: Onyx plan cannot switch voice")
    if language_code != LANGUAGE_CODE:
        raise OnyxPreflightError("language mismatch: Varginha candidate requires en-US")
    if fallback:
        raise OnyxPreflightError("fallback is forbidden; no silent voice substitution")

    parts = _sentence_parts(text)
    if not parts:
        raise OnyxPreflightError("no sentence boundary could be created")
    oversized = [len(part) for part in parts if len(part) > max_characters]
    if oversized:
        raise OnyxPreflightError(
            "a single sentence exceeds the provider limit; refusing mid-sentence splitting"
        )

    chunks: list[str] = []
    current = ""
    for part in parts:
        candidate = current + part
        if current and len(candidate) > max_characters:
            chunks.append(current)
            current = part
        else:
            current = candidate
    if current:
        chunks.append(current)

    segments = [
        {
            "index": index,
            "text": chunk,
            "character_count": len(chunk),
            "sha256": _sha256_text(chunk),
        }
        for index, chunk in enumerate(chunks, start=1)
    ]
    reconstructed = "".join(segment["text"] for segment in segments)
    if reconstructed != text:
        raise OnyxPreflightError("segment reconstruction changed the source text")

    reasons = ["EXTERNAL_CALL_DISABLED", "NO_ACTIVE_ONYX_ADAPTER"]
    if not model:
        reasons.append("MODEL_NOT_PINNED")
    return {
        "status": "BLOCKED",
        "provider": provider,
        "voice": voice,
        "language_code": language_code,
        "model": model,
        "fallback": None,
        "max_input_characters": max_characters,
        "source_character_count": len(text),
        "source_sha256": _sha256_text(text),
        "reconstructed_sha256": _sha256_text(reconstructed),
        "segment_count": len(segments),
        "segments": segments,
        "reason_codes": reasons,
        "network_called": False,
        "audio_generated": False,
        "estimated_cost_cents": 0,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model")
    args = parser.parse_args(argv)
    try:
        text = args.input.read_text(encoding="utf-8")
        report = build_plan(text, model=args.model)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(report, ensure_ascii=False))
        return 1
    except (OSError, UnicodeError, OnyxPreflightError) as exc:
        print(f"ONYX PREFLIGHT BLOCKED: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
