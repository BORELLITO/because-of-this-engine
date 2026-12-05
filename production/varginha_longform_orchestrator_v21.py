"""Serial V2.1 orchestrator for the Varginha Qwen V2 longform lane.

It creates and audits the eight-agent plan. It never delegates parallel work,
starts a provider, calls TTS, renders, changes clips, publishes, or promotes a
HOLD to approval.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Mapping

from production.copilot_analysis_agents_v1 import AGENT_ORDER
from production.varginha_longform_contract_v21 import (
    EPISODE_ID,
    LANE_ID,
    build_agent_plan,
    validate_record,
)


def evaluate_record(record: Mapping[str, Any], *, repo_root: Path | None = None,
                    episode_root: Path | None = None) -> dict[str, Any]:
    contract = validate_record(record, repo_root=repo_root, episode_root=episode_root)
    plan = build_agent_plan(contract["contract_revision"])
    receipts = record.get("agent_receipts")
    completed = []
    if isinstance(receipts, list):
        completed = [
            receipt.get("agent_id") for receipt in receipts
            if isinstance(receipt, Mapping) and receipt.get("status") == "TESTADO"
        ]
    next_agent = next((agent for agent in AGENT_ORDER if agent not in completed), None)
    failures = list(contract["failures"])
    holds = list(contract["holds"])
    status = contract["status"]
    if status == "TESTADO":
        status = "HOLD"
        holds.append("human owner approval is required before any production authorization")
    return {
        "schema_version": "varginha-longform-orchestrator-v21-1.0",
        "status": status,
        "orchestration": "SEQUENTIAL_REUSE_CANONICAL_AGENT",
        "engine": "Engine V2.1",
        "lane_id": LANE_ID,
        "episode_id": EPISODE_ID,
        "agent_order": list(AGENT_ORDER),
        "agent_count": len(AGENT_ORDER),
        "agent_plan": plan,
        "completed_agents": completed,
        "next_agent": next_agent,
        "failures": failures,
        "holds": holds,
        "production_enablement": False,
        "production_started": False,
        "tts_called": False,
        "render_called": False,
        "publication": "MANUAL_ONLY_NOT_RUN",
        "parallel": False,
        "max_mutating_subagents": 1,
        "contract_revision": contract["contract_revision"],
        "next_action": "resolve:" + ",".join(failures + holds) if failures or holds else "human_owner_review",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        if not isinstance(record, Mapping):
            raise ValueError("record must be an object")
        report = evaluate_record(record, repo_root=args.repo_root.resolve(), episode_root=args.record.parent.resolve())
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        report = {"schema_version": "varginha-longform-orchestrator-v21-1.0", "status": "BLOCKED", "engine": "Engine V2.1", "lane_id": LANE_ID, "episode_id": EPISODE_ID, "agent_order": list(AGENT_ORDER), "agent_count": len(AGENT_ORDER), "failures": [f"invalid_record:{exc}"], "production_enablement": False, "production_started": False, "tts_called": False, "render_called": False, "publication": "MANUAL_ONLY_NOT_RUN", "parallel": False, "max_mutating_subagents": 1}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0 if report["status"] == "TESTADO" else 2


if __name__ == "__main__":
    raise SystemExit(main())
