#!/usr/bin/env python3
"""Fail-closed local runner template for the locked Varginha Qwen V2 lane.

This file is a runner template only. It does not download models, select a
fallback voice, or start production automatically. The runtime package must
provide real model/tokenizer/reference artifacts whose hashes pass the
canonical preflight before this script is invoked.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any


PROFILE = "bot-longform-en-us-qwen-v2"
PROVIDER = "qwen3_tts_local"
MODEL_ID = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
MODEL_REVISION = "fd4b254389122332181a7c3db7f27e918eec64e3"
EPISODE_ID = "varginha-0001"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_manifest(root: Path) -> dict[str, Any]:
    manifest_path = root / "runtime.json"
    if not manifest_path.is_file():
        raise RuntimeError("BLOCKED: runtime.json is missing")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("BLOCKED: runtime.json is invalid") from exc
    if not isinstance(manifest, dict):
        raise RuntimeError("BLOCKED: runtime.json must be an object")

    locked = {
        "manifest_version": 1,
        "episode_id": EPISODE_ID,
        "scope": "longform_documentary_16x9",
        "profile": PROFILE,
        "provider": PROVIDER,
        "model_id": MODEL_ID,
        "model_revision": MODEL_REVISION,
        "fallback": False,
        "production_enablement": False,
        "publication_enablement": False,
        "duration_min_seconds": 480,
        "duration_max_seconds": 600,
    }
    for key, expected in locked.items():
        if manifest.get(key) != expected:
            raise RuntimeError(
                f"BLOCKED: manifest field {key!r} must equal {expected!r}"
            )

    required = ("runner", "model", "tokenizer", "reference_audio", "reference_transcript")
    for key in required:
        entry = manifest.get(key)
        if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
            raise RuntimeError(f"BLOCKED: manifest entry {key!r} is missing")

    return manifest


def contained_path(root: Path, relative: str, label: str) -> Path:
    candidate = Path(relative)
    if candidate.is_absolute() or ".." in candidate.parts:
        raise RuntimeError(f"BLOCKED: {label} escapes the runtime root")
    path = root / candidate
    if path.is_symlink():
        raise RuntimeError(f"BLOCKED: {label} must not be a symlink")
    if not path.exists():
        raise RuntimeError(f"BLOCKED: {label} is missing: {relative}")
    if not path.resolve().is_relative_to(root.resolve()):
        raise RuntimeError(f"BLOCKED: {label} resolves outside the runtime root")
    return path


def verify_file_hash(path: Path, entry: dict[str, Any], label: str) -> None:
    if path.is_dir():
        raise RuntimeError(f"BLOCKED: {label} must be a file in runner.py")
    expected = entry.get("sha256")
    if not isinstance(expected, str) or len(expected) != 64:
        raise RuntimeError(f"BLOCKED: {label} has no valid SHA-256")
    observed = sha256_file(path)
    if observed != expected:
        raise RuntimeError(f"BLOCKED: {label} SHA-256 mismatch")


def read_reference_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        raise RuntimeError("BLOCKED: approved reference transcript is empty")
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime-root", type=Path, required=True)
    parser.add_argument("--text-file", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--device", required=True, help="Explicit torch device, e.g. cuda:0")
    args = parser.parse_args()

    root = args.runtime_root.expanduser().resolve()
    manifest = load_manifest(root)

    runner_path = contained_path(root, manifest["runner"]["path"], "runner")
    if runner_path.resolve() != Path(__file__).resolve():
        raise RuntimeError(
            "BLOCKED: invoked runner does not match the manifest runner path"
        )
    verify_file_hash(runner_path, manifest["runner"], "runner")

    model_file = contained_path(root, manifest["model"]["path"], "model")
    tokenizer_file = contained_path(root, manifest["tokenizer"]["path"], "tokenizer")
    reference_audio = contained_path(
        root, manifest["reference_audio"]["path"], "reference audio"
    )
    reference_transcript = contained_path(
        root, manifest["reference_transcript"]["path"], "reference transcript"
    )
    verify_file_hash(model_file, manifest["model"], "model")
    verify_file_hash(tokenizer_file, manifest["tokenizer"], "tokenizer")
    if not model_file.parent.is_dir() or not tokenizer_file.parent.is_dir():
        raise RuntimeError("BLOCKED: model and tokenizer parent directories are missing")
    verify_file_hash(reference_audio, manifest["reference_audio"], "reference audio")
    verify_file_hash(
        reference_transcript,
        manifest["reference_transcript"],
        "reference transcript",
    )

    text_file = args.text_file.expanduser().resolve()
    if not text_file.is_file():
        raise RuntimeError("BLOCKED: narration text file is missing")
    narration = text_file.read_text(encoding="utf-8").strip()
    if not narration:
        raise RuntimeError("BLOCKED: narration text is empty")

    output = args.output.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise RuntimeError("BLOCKED: refusing to overwrite an existing output")

    # Offline-only imports and loading. No network download and no fallback.
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    import soundfile as sf
    import torch
    from qwen_tts import Qwen3TTSModel

    if not torch.cuda.is_available() and args.device.startswith("cuda"):
        raise RuntimeError("BLOCKED: requested CUDA device is unavailable")

    model = Qwen3TTSModel.from_pretrained(
        str(model_file.parent),
        device_map=args.device,
        dtype=torch.bfloat16 if args.device.startswith("cuda") else torch.float32,
        local_files_only=True,
    )
    wavs, sample_rate = model.generate_voice_clone(
        text=narration,
        language="English",
        ref_audio=str(reference_audio),
        ref_text=read_reference_text(reference_transcript),
    )
    if not wavs:
        raise RuntimeError("BLOCKED: Qwen returned no waveform")
    sf.write(str(output), wavs[0], sample_rate)
    print(json.dumps({
        "status": "AUDIO_GENERATED",
        "episode_id": EPISODE_ID,
        "profile": PROFILE,
        "model_id": MODEL_ID,
        "model_revision": MODEL_REVISION,
        "device": args.device,
        "output": str(output),
        "sample_rate": sample_rate,
        "fallback_used": False,
    }, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
