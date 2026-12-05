"""Fail-closed editorial preparation gate for the canonical Runflow.

This gate is read-only. It binds the Brazil Files 22-checkpoint contract, the
eight canonical skills/agents, the queue handoff and the visual clip dossier
before media work can start. Historical non-Brazil packages remain eligible
for the existing preview compatibility lane; new Brazil Files packages must
carry real receipts and verified visual candidates.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from production.brazil_files_canonical_crosswalk_v1 import validate_crosswalk
from production.brazil_files_orchestrator import (
    validate_clip_selection_dossier,
    validate_flow_receipts,
)
from production.copilot_runflow_handoff_v1 import validate_runflow_handoff
from production.varginha_longform_orchestrator_v21 import evaluate_record as evaluate_varginha_record
from production.skills_registry_v21 import validate_skill_registry


HISTORICAL_COMPATIBILITY_EPISODES = frozenset({"episode-005"})

# These paths intentionally match the existing Brazil Files staging contract
# used by production/brazil_files_ep001_preflight_v1.py and the orchestrator.
REQUIRED_BRAZIL_FILES = (
    "flow-receipts.json",
    "agent-receipts.json",
    "queue-state.json",
    "clip-selection-dossier.json",
)


def _read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"invalid preparation JSON: {path}: {exc}") from exc


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _is_brazil_files(record: Mapping[str, Any]) -> bool:
    values = (
        str(record.get("editorial_era") or ""),
        str(record.get("editorial_mode") or ""),
        str(record.get("series_id") or ""),
    )
    normalized = {"".join(ch for ch in value.lower() if ch.isalnum()) for value in values}
    return bool(normalized & {"brazilfiles", "brazilfilesdocumentary"})


def _agent_receipts(value: Any) -> list[Mapping[str, Any]]:
    if isinstance(value, list):
        return [item for item in value if isinstance(item, Mapping)]
    if isinstance(value, Mapping) and isinstance(value.get("receipts"), list):
        return [item for item in value["receipts"] if isinstance(item, Mapping)]
    return []


def build_preparation_report(
    *,
    repo_root: Path,
    episode_root: Path,
    record: Mapping[str, Any],
) -> dict[str, Any]:
    if str(record.get("episode_id") or "") == "varginha-0001":
        scoped = evaluate_varginha_record(
            record,
            repo_root=repo_root,
            episode_root=episode_root,
        )
        scoped.update({
            "schema_version": "because-of-this-runflow-preparation-1.0",
            "receipt_policy": "Varginha Qwen V2 eight-agent serial longform contract",
            "brazil_files_contract": False,
            "runflow_eligible": False,
            "can_start_engine": False,
            "production_started": False,
            "network_started": False,
            "estimated_cost_cents": 0,
        })
        scoped["holds"] = list(scoped.get("holds", []))
        scoped["holds"].append("Varginha remains HOLD until owner approval and all scoped evidence pass")
        scoped["next_action"] = "resolve:" + ",".join(scoped.get("failures", []) + scoped["holds"])
        return scoped

    skills = validate_skill_registry()
    crosswalk = validate_crosswalk()
    errors = [
        *(f"skills:{error}" for error in skills["errors"]),
        *(f"crosswalk:{error}" for error in crosswalk.get("errors", [])),
    ]
    brazil_files = _is_brazil_files(record)
    report: dict[str, Any] = {
        "schema_version": "because-of-this-runflow-preparation-1.0",
        "episode_id": record.get("episode_id"),
        "episode_root": episode_root.relative_to(repo_root).as_posix(),
        "editorial_mode": record.get("editorial_mode"),
        "brazil_files_contract": brazil_files,
        "skills": skills,
        "crosswalk": crosswalk,
        "network_started": False,
        "parallel": False,
        "can_start_engine": False,
        "production_started": False,
        "estimated_cost_cents": 0,
        "errors": errors,
        "warnings": [],
    }
    if not brazil_files:
        if str(record.get("episode_id") or "") not in HISTORICAL_COMPATIBILITY_EPISODES:
            errors.append(
                "non-Brazil package is not registered for compatibility preview"
            )
            report.update({
                "status": "RUNFLOW_PREPARATION_BLOCKED",
                "receipt_policy": "unsupported_non_brazil_package",
                "runflow_eligible": False,
                "errors": errors,
            })
            return report
        report.update({
            "status": "RUNFLOW_PREPARATION_COMPATIBILITY_PASS",
            "receipt_policy": "historical_package_compatibility",
            "runflow_eligible": not errors,
        })
        report["warnings"].append(
            "historical non-Brazil package: Brazil Files receipts are not required for this preview lane"
        )
        return report

    missing = [
        relative for relative in REQUIRED_BRAZIL_FILES
        if not (episode_root / relative).is_file()
    ]
    if missing:
        errors.extend(f"missing Brazil Files preparation evidence:{relative}" for relative in missing)
    else:
        try:
            flow_receipts = _read_json(episode_root / REQUIRED_BRAZIL_FILES[0])
            flow_report = validate_flow_receipts(flow_receipts)
            report["flow_receipts"] = flow_report
            if flow_report["status"] != "FLOW_PASS":
                errors.extend(
                    f"editorial-flow:{item}"
                    for item in flow_report.get("failed_blocks", [])
                )

            clip_dossier = _read_json(episode_root / REQUIRED_BRAZIL_FILES[3])
            clip_report = validate_clip_selection_dossier(clip_dossier)
            report["clip_dossier"] = clip_report
            if clip_report["status"] != "PASS":
                errors.extend(
                    f"clip-dossier:{item}"
                    for item in clip_report.get("errors", ["visual dossier blocked"])
                )

            queue_state = _read_json(episode_root / REQUIRED_BRAZIL_FILES[2])
            receipts = _agent_receipts(
                _read_json(episode_root / REQUIRED_BRAZIL_FILES[1])
            )
            policy_path = repo_root / "production/active_engine_policy.json"
            memory_path = repo_root / "ESTADO_ATUAL.md"
            handoff = validate_runflow_handoff(
                queue_state,
                receipts,
                memory_revision=_sha256(memory_path),
                engine_policy_sha256=_sha256(policy_path),
                crosswalk_report=crosswalk,
            )
            report["runflow_handoff"] = handoff
            if handoff["status"] != "READY_FOR_RUNFLOW_PREPARATION_GATE":
                errors.extend(f"handoff:{item}" for item in handoff["errors"])
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f"preparation evidence invalid:{exc}")

    report.update({
        "status": "RUNFLOW_PREPARATION_PASS" if not errors else "RUNFLOW_PREPARATION_BLOCKED",
        "receipt_policy": "Brazil Files 22 checkpoints plus eight canonical receipts at the episode staging root",
        "runflow_eligible": not errors,
        "errors": errors,
    })
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--episode-root", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args(argv)
    root = args.repo_root.resolve()
    episode_root = (root / args.episode_root).resolve()
    try:
        record_path = episode_root / "production-record.json"
        record = _read_json(record_path)
        if not isinstance(record, Mapping):
            raise ValueError("production record must be an object")
        report = build_preparation_report(
            repo_root=root,
            episode_root=episode_root,
            record=record,
        )
    except (OSError, ValueError, KeyError, TypeError) as exc:
        report = {
            "schema_version": "because-of-this-runflow-preparation-1.0",
            "status": "RUNFLOW_PREPARATION_BLOCKED",
            "runflow_eligible": False,
            "network_started": False,
            "parallel": False,
            "can_start_engine": False,
            "production_started": False,
            "estimated_cost_cents": 0,
            "errors": [str(exc)],
        }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0 if report.get("runflow_eligible") else 1


if __name__ == "__main__":
    raise SystemExit(main())
