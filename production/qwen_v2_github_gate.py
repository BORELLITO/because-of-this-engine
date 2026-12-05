"""GitHub-only execution gate for the scoped Varginha Qwen V2 longform path.

This is the only entry gate for Varginha in the canonical Runflow Mestre.  It
does not download weights, execute a runner, call TTS, or select a fallback.
It proves that the run is on GitHub Actions, in the canonical repository, and
that the private Qwen runtime passes the read-only integrity preflight.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

from production.qwen_v2_runtime_preflight import check_runtime


CANONICAL_REPOSITORY = "BORELLITO/because-of-this-engine"
VARGINHA_EPISODE_ID = "varginha-0001"


def evaluate(root: Path, env: dict[str, str] | None = None,
             episode_id: str = VARGINHA_EPISODE_ID) -> dict[str, Any]:
    """Evaluate the GitHub-only gate without invoking any audiovisual runtime."""
    env = dict(os.environ if env is None else env)
    report: dict[str, Any] = {
        "status": "BLOCKED",
        "execution_surface": "github_actions",
        "repository": env.get("GITHUB_REPOSITORY"),
        "episode_id": episode_id,
        "root": str(root.expanduser().resolve()),
        "network_used": False,
        "tts_called": False,
        "download_attempted": False,
        "fallback_allowed": False,
        "failures": [],
    }

    if env.get("GITHUB_ACTIONS", "").lower() != "true":
        report["failures"].append("GITHUB_ACTIONS must be true")
    if env.get("GITHUB_REPOSITORY") != CANONICAL_REPOSITORY:
        report["failures"].append(
            f"GITHUB_REPOSITORY must equal {CANONICAL_REPOSITORY!r}"
        )
    if episode_id != VARGINHA_EPISODE_ID:
        report["failures"].append(
            f"episode_id must equal {VARGINHA_EPISODE_ID!r}"
        )

    workspace = env.get("GITHUB_WORKSPACE")
    resolved_root = root.expanduser().resolve()
    if not workspace:
        report["failures"].append("GITHUB_WORKSPACE is required")
    else:
        resolved_workspace = Path(workspace).expanduser().resolve()
        if not resolved_root.is_relative_to(resolved_workspace):
            report["failures"].append(
                "Qwen runtime root must remain inside GITHUB_WORKSPACE"
            )

    if report["failures"]:
        report["next"] = "stop; do not install media dependencies or run audiovisual stages"
        return report

    runtime = check_runtime(resolved_root)
    report["runtime_preflight"] = runtime
    if runtime["status"] != "READY_FOR_MANUAL_QWEN_PREFLIGHT":
        report["failures"].append(
            "Qwen V2 runtime preflight is not READY_FOR_MANUAL_QWEN_PREFLIGHT"
        )
        report["next"] = (
            "provision and verify the locked Qwen V2 runtime inside GitHub Actions; "
            "do not use Charon or another fallback"
        )
        return report

    report["status"] = "READY_FOR_MANUAL_QWEN_PREFLIGHT"
    report["next"] = (
        "continue only through the separately authorized Qwen voice gate; "
        "this gate still does not call TTS"
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--episode-id", required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    report = evaluate(args.root, episode_id=args.episode_id)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(
        json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    return 0 if report["status"] == "READY_FOR_MANUAL_QWEN_PREFLIGHT" else 2


if __name__ == "__main__":
    raise SystemExit(main())
