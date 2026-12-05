"""Read-only scanner for recovering the original local Qwen V2 runtime.

The scanner never downloads, imports, executes, copies, or modifies an artifact.
It only walks explicitly known local cache roots and reports candidate paths and
metadata. Hashing is opt-in because model files can be several gigabytes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any, Iterable


MODEL_NAME = "Qwen3-TTS-12Hz-1.7B-Base"
TOKENIZER_NAME = "Qwen3-TTS-Tokenizer-12Hz"
MODEL_SHA256 = "38fc7fc51c5e776e840414b6fd443962e9411b9654888fd7913e4da643cb857c"
TOKENIZER_SHA256 = "836b7b357f5ea43e889936a3709af68dfe3751881acefe4ecf0dbd30ba571258"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def default_roots() -> list[Path]:
    home = Path.home()
    values = [
        os.environ.get("BECAUSE_OF_THIS_QWEN_V2_ROOT"),
        os.environ.get("HF_HOME"),
        os.environ.get("HUGGINGFACE_HUB_CACHE"),
        os.environ.get("TRANSFORMERS_CACHE"),
        str(home / ".cache" / "because-of-this" / "qwen-v2"),
        str(home / ".cache" / "huggingface" / "hub"),
        os.environ.get("LOCALAPPDATA"),
        os.environ.get("USERPROFILE"),
    ]
    roots: list[Path] = []
    seen: set[str] = set()
    for value in values:
        if not value:
            continue
        path = Path(value).expanduser()
        key = os.path.normcase(str(path))
        if key not in seen:
            roots.append(path)
            seen.add(key)
    return roots


def _classify(path: Path) -> str | None:
    lower_parts = [part.lower() for part in path.parts]
    name = path.name.lower()
    model_marker = MODEL_NAME.lower()
    tokenizer_marker = TOKENIZER_NAME.lower()
    if name == "model.safetensors" and any(model_marker in part for part in lower_parts):
        return "model_weights"
    if name == "model.safetensors" and any(tokenizer_marker in part for part in lower_parts):
        return "tokenizer_weights"
    if name in {"runner.py", "qwen_runner.py", "tts_runner.py"}:
        return "runner"
    if "receipt" in name or name in {"runtime.json", "perfil-de-voz.json"}:
        return "receipt_or_manifest"
    return None


def _iter_files(root: Path) -> Iterable[Path]:
    if not root.exists() or not root.is_dir():
        return
    for current, directories, files in os.walk(root, followlinks=False):
        directories[:] = [directory for directory in directories if not (Path(current) / directory).is_symlink()]
        for filename in files:
            path = Path(current) / filename
            if not path.is_symlink():
                yield path


def scan(roots: Iterable[Path], include_hash: bool = False, max_candidates: int = 200) -> dict[str, Any]:
    candidates: list[dict[str, Any]] = []
    scanned_roots: list[str] = []
    seen: set[str] = set()
    for root in roots:
        root = root.expanduser()
        scanned_roots.append(str(root))
        for path in _iter_files(root):
            kind = _classify(path)
            if kind is None:
                continue
            key = os.path.normcase(str(path.resolve()))
            if key in seen:
                continue
            seen.add(key)
            record: dict[str, Any] = {
                "kind": kind,
                "path": str(path),
                "bytes": path.stat().st_size,
            }
            if include_hash:
                record["sha256"] = sha256_file(path)
                if kind == "model_weights":
                    record["matches_locked_hash"] = record["sha256"] == MODEL_SHA256
                elif kind == "tokenizer_weights":
                    record["matches_locked_hash"] = record["sha256"] == TOKENIZER_SHA256
            candidates.append(record)
            if len(candidates) >= max_candidates:
                return {
                    "status": "FOUND_CANDIDATES",
                    "candidates": candidates,
                    "scanned_roots": scanned_roots,
                    "candidate_limit_reached": True,
                    "network_used": False,
                    "files_copied": False,
                    "files_executed": False,
                }
    return {
        "status": "FOUND_CANDIDATES" if candidates else "NOT_FOUND",
        "candidates": candidates,
        "scanned_roots": scanned_roots,
        "candidate_limit_reached": False,
        "network_used": False,
        "files_copied": False,
        "files_executed": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", action="append", type=Path, help="explicit local root; repeatable")
    parser.add_argument("--hash", action="store_true", help="hash candidates; reads each candidate file")
    parser.add_argument("--max-candidates", type=int, default=200)
    args = parser.parse_args()
    roots = args.root if args.root else default_roots()
    report = scan(roots, include_hash=args.hash, max_candidates=args.max_candidates)
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if report["status"] == "FOUND_CANDIDATES" else 2


if __name__ == "__main__":
    raise SystemExit(main())
