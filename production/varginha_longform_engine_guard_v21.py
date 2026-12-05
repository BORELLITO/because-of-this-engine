"""Fail-closed scoped guard for the Varginha Qwen V2 longform lane."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Mapping

from production.varginha_longform_contract_v21 import EPISODE_ID, LANE_ID, validate_record


def evaluate(record: Mapping[str, Any], env: dict[str, str] | None = None,
             *, episode_root: Path | None = None) -> dict[str, Any]:
    env = dict(os.environ if env is None else env)
    failures = []
    if env.get("GITHUB_ACTIONS", "").lower() != "true":
        failures.append("GITHUB_ACTIONS must be true")
    if env.get("GITHUB_REPOSITORY") != "BORELLITO/because-of-this-engine":
        failures.append("GITHUB_REPOSITORY must be the canonical repository")
    if str(record.get("episode_id")) != EPISODE_ID:
        failures.append("record episode_id is not Varginha")
    if str(record.get("lane_id")) != LANE_ID:
        failures.append("record lane_id is not the scoped Qwen lane")
    contract = validate_record(record, episode_root=episode_root)
    failures.extend(contract["failures"])
    report = {
        "status": "BLOCKED" if failures else ("HOLD" if contract["holds"] else "TESTADO"),
        "engine": "Engine V2.1",
        "lane_id": LANE_ID,
        "episode_id": EPISODE_ID,
        "execution_surface": "github_actions",
        "queue": "because-of-this-canonical-engine",
        "parallel": False,
        "max_mutating_subagents": 1,
        "fallback_allowed": False,
        "tts_called": False,
        "render_called": False,
        "publication": "MANUAL_ONLY_NOT_RUN",
        "failures": failures,
        "holds": contract["holds"],
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        report = evaluate(record, episode_root=args.record.parent.resolve())
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        report = {"status": "BLOCKED", "failures": [f"invalid_record:{exc}"], "tts_called": False, "render_called": False}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0 if report["status"] == "TESTADO" else 2


if __name__ == "__main__":
    raise SystemExit(main())
