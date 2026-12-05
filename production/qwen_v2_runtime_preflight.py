"""Fail-closed locator and integrity preflight for the Varginha Qwen V2 runtime.

This module never downloads a model, calls TTS, or executes a runner.  It only
reads a local manifest and verifies that the declared runner, model, tokenizer,
reference audio, and transcript exist at the configured runtime root.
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
MODEL = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
MODEL_REVISION = "fd4b254389122332181a7c3db7f27e918eec64e3"
EXPECTED_MODEL_SHA256 = "38fc7fc51c5e776e840414b6fd443962e9411b9654888fd7913e4da643cb857c"
EXPECTED_TOKENIZER_SHA256 = "836b7b357f5ea43e889936a3709af68dfe3751881acefe4ecf0dbd30ba571258"
EXPECTED_REFERENCE_SHA256 = "222b46c124e27b50dddbb1d8792fb4a179a038435d35c9905fe7ad7f87d1a596"
EXPECTED_TRANSCRIPT_SHA256 = "f378c1d239d5c38bbe9cf955faf1257d8eba97af8e3c322cd1b68ac6fe9985e7"
DEFAULT_ROOT = Path(
    os.environ.get("BECAUSE_OF_THIS_QWEN_V2_ROOT", "~/.cache/because-of-this/qwen-v2")
).expanduser()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_tree(path: Path) -> str:
    """Hash a directory deterministically without following symlinks."""
    digest = hashlib.sha256()
    files = sorted(item for item in path.rglob("*") if item.is_file() and not item.is_symlink())
    for item in files:
        relative = item.relative_to(path).as_posix().encode("utf-8")
        digest.update(relative + b"\0" + sha256_file(item).encode("ascii") + b"\n")
    return digest.hexdigest()


def _required_entry(manifest: dict[str, Any], key: str) -> dict[str, Any] | None:
    value = manifest.get(key)
    return value if isinstance(value, dict) else None


def _verify_entry(root: Path, entry: dict[str, Any] | None, key: str,
                  expected_hash: str | None, missing: list[str], failures: list[str],
                  verified: dict[str, Any]) -> None:
    if entry is None or not isinstance(entry.get("path"), str) or not entry["path"].strip():
        missing.append(key)
        return
    relative = Path(entry["path"])
    if relative.is_absolute() or ".." in relative.parts:
        failures.append(f"{key}: path must stay inside runtime root")
        return
    path = root / relative
    if path.is_symlink():
        failures.append(f"{key}: symlinks are not allowed")
        return
    resolved = path.resolve()
    if not resolved.is_relative_to(root):
        failures.append(f"{key}: resolved path must stay inside runtime root")
        return
    if not path.is_file() and not path.is_dir():
        missing.append(f"{key}:{relative}")
        return
    hash_mode = entry.get("hash_mode", "file")
    if path.is_dir() and hash_mode != "tree":
        failures.append(f"{key}: directory requires hash_mode=tree")
        return
    if path.is_file() and hash_mode != "file":
        failures.append(f"{key}: file requires hash_mode=file")
        return
    observed = sha256_tree(path) if path.is_dir() else sha256_file(path)
    declared = entry.get("sha256")
    if declared != observed:
        failures.append(f"{key}: manifest hash does not match file")
        return
    if expected_hash is not None and observed != expected_hash:
        failures.append(f"{key}: file hash does not match locked profile")
        return
    verified[key] = {"path": str(relative), "sha256": observed}


def check_runtime(root: Path = DEFAULT_ROOT) -> dict[str, Any]:
    """Return a machine-readable readiness report without side effects."""
    root = root.expanduser().resolve()
    manifest_path = root / "runtime.json"
    report: dict[str, Any] = {
        "status": "BLOCKED",
        "profile": PROFILE,
        "root": str(root),
        "manifest": str(manifest_path),
        "missing": [],
        "failures": [],
        "verified": {},
        "tts_called": False,
        "download_attempted": False,
        "fallback_allowed": False,
    }
    if not manifest_path.is_file():
        report["missing"].append("runtime.json")
        report["next"] = "create runtime.json from docs/QWEN_V2_RUNTIME_SETUP.md"
        return report
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        report["failures"].append("runtime.json is not valid UTF-8 JSON")
        report["next"] = "repair runtime.json; do not run TTS"
        return report
    if not isinstance(manifest, dict):
        report["failures"].append("runtime.json root must be an object")
        report["next"] = "repair runtime.json; do not run TTS"
        return report

    locked = {
        "manifest_version": 1,
        "episode_id": "varginha-0001",
        "scope": "longform_documentary_16x9",
        "profile": PROFILE,
        "provider": PROVIDER,
        "model_id": MODEL,
        "model_revision": MODEL_REVISION,
        "fallback": False,
        "production_enablement": False,
        "publication_enablement": False,
        "duration_min_seconds": 480,
        "duration_max_seconds": 600,
    }
    for key, expected in locked.items():
        if manifest.get(key) != expected:
            report["failures"].append(f"{key} must equal locked value {expected!r}")

    runner = _required_entry(manifest, "runner")
    if runner is not None and runner.get("type") not in {"python_script", "python_module", "binary"}:
        report["failures"].append("runner.type must be python_script, python_module, or binary")
    _verify_entry(root, runner, "runner", None,
                  report["missing"], report["failures"], report["verified"])
    _verify_entry(root, _required_entry(manifest, "model"), "model",
                  EXPECTED_MODEL_SHA256, report["missing"], report["failures"], report["verified"])
    _verify_entry(root, _required_entry(manifest, "tokenizer"), "tokenizer",
                  EXPECTED_TOKENIZER_SHA256, report["missing"], report["failures"], report["verified"])
    _verify_entry(root, _required_entry(manifest, "reference_audio"), "reference_audio",
                  EXPECTED_REFERENCE_SHA256, report["missing"], report["failures"], report["verified"])
    _verify_entry(root, _required_entry(manifest, "reference_transcript"), "reference_transcript",
                  EXPECTED_TRANSCRIPT_SHA256, report["missing"], report["failures"], report["verified"])

    if not report["missing"] and not report["failures"]:
        report["status"] = "READY_FOR_MANUAL_QWEN_PREFLIGHT"
        report["next"] = "run the separate authorized Qwen voice gate; this command still does not call TTS"
    else:
        report["next"] = "provide only the missing or corrected local files; do not use a fallback voice"
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT,
                        help="private runtime root; defaults to BECAUSE_OF_THIS_QWEN_V2_ROOT or ~/.cache/because-of-this/qwen-v2")
    args = parser.parse_args()
    report = check_runtime(args.root)
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    return 0 if report["status"] == "READY_FOR_MANUAL_QWEN_PREFLIGHT" else 2


if __name__ == "__main__":
    raise SystemExit(main())
