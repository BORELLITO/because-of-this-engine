"""Read-only consistency audit for the canonical Because Of This state.

This module does not start the engine, access the network, call providers,
write files, render media, access Drive, or publish. It detects conflicts
between the active policy, immutable core, current state and operational
configuration before an agent or integration is allowed to proceed.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(_read_text(path))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _finding(code: str, severity: str, message: str, paths: list[str]) -> dict[str, Any]:
    return {"code": code, "severity": severity, "message": message, "paths": paths}


def audit_repository(repo_root: Path) -> dict[str, Any]:
    policy_path = repo_root / "production" / "active_engine_policy.json"
    candidate_path = repo_root / "production" / "longform_candidate_policy_v1.json"
    immutable_path = repo_root / "production" / "immutable_core_policy_v1.json"
    state_path = repo_root / "ESTADO_ATUAL.md"
    readme_path = repo_root / "README.md"
    env_path = repo_root / ".env.example"

    policy = _read_json(policy_path)
    candidate = _read_json(candidate_path)
    immutable = _read_json(immutable_path)
    state = _read_text(state_path)
    readme = _read_text(readme_path)
    env_example = _read_text(env_path)

    findings: list[dict[str, Any]] = []
    editorial = policy.get("editorial_contract")
    editorial = editorial if isinstance(editorial, dict) else {}
    voice = policy.get("voice_policy")
    voice = voice if isinstance(voice, dict) else {}
    render = policy.get("render_contract")
    render = render if isinstance(render, dict) else {}
    immutable_contract = immutable.get("immutable_contract")
    immutable_contract = immutable_contract if isinstance(immutable_contract, dict) else {}
    immutable_runtime = immutable_contract.get("runtime")
    immutable_runtime = immutable_runtime if isinstance(immutable_runtime, dict) else {}

    surface = policy.get("surface_classification")
    surface = surface if isinstance(surface, dict) else {}
    candidate_voice = candidate.get("voice")
    candidate_voice = candidate_voice if isinstance(candidate_voice, dict) else {}
    candidate_duration = candidate.get("duration_range_seconds")
    candidate_duration = candidate_duration if isinstance(candidate_duration, dict) else {}
    candidate_approval = candidate.get("approval_authority")
    candidate_approval = candidate_approval if isinstance(candidate_approval, dict) else {}
    lanes_are_explicit = (
        surface.get("status") == "HISTORICAL_COMPATIBILITY_ONLY"
        and surface.get("editorial_authority") is False
        and surface.get("new_longform_selection") == "FORBIDDEN"
        and surface.get("current_editorial_candidate") == "production/longform_candidate_policy_v1.json"
        and candidate.get("status") == "BLOCKED_FOR_PRODUCTION"
        and candidate.get("flow") == "Qwen V2"
        and candidate.get("format") == "longform"
        and surface.get("cross_lane_import") == "FORBIDDEN"
        and candidate.get("no_cross_lane_import") is True
        and candidate.get("production_enablement") is False
        and candidate.get("render_enablement") is False
        and candidate_voice.get("master_receipt_required") is True
        and candidate_voice.get("fallback") == "forbidden"
        and candidate.get("reviewer_approval_required") is True
        and candidate_approval.get("reviewer_agent_id") == "qa_release_reviewer"
        and candidate_approval.get("hash_binding") == "review_candidate_sha256"
    )
    if not lanes_are_explicit:
        findings.append(_finding(
            "LANE_SEPARATION_INVALID",
            "BLOCKING",
            "A separação das lanes ou uma trava da candidata longform está inconsistente.",
            ["production/active_engine_policy.json", "production/longform_candidate_policy_v1.json"],
        ))

    current_state_header = "\n".join(state.splitlines()[:30]).lower()
    longform_state = "somente documentários longos" in current_state_header
    state_lower = state.lower()
    qwen_state = (
        "referência vocal aprovada como **qwen v2**" in state_lower
        or "qwen v2 como referência vocal" in state_lower
    )
    policy_short_window = (
        render.get("duration_target_max_seconds") == 75
        and render.get("duration_exception_max_seconds") == 80
    )
    policy_charon = (
        policy.get("voice_provider") == "gemini_tts"
        and voice.get("voice_name") == "Charon"
    )

    if longform_state and policy_short_window and not lanes_are_explicit:
        findings.append(_finding(
            "EDITORIAL_FORMAT_CONFLICT",
            "BLOCKING",
            "O estado atual declara longform, mas a política ativa mantém janela de 60–75 segundos.",
            ["ESTADO_ATUAL.md", "production/active_engine_policy.json"],
        ))

    if qwen_state and policy_charon and not lanes_are_explicit:
        findings.append(_finding(
            "VOICE_PROFILE_CONFLICT",
            "BLOCKING",
            "O estado atual registra Qwen V2 como referência vigente, mas a política ativa declara Gemini/Charon.",
            ["ESTADO_ATUAL.md", "production/active_engine_policy.json"],
        ))

    env_lower = env_example.lower()
    env_declares_legacy_provider = (
        "canonical narration provider" in env_lower
        or "canonical provedor de narração" in env_lower
    ) and ("piper" in env_lower or "v7.1" in env_lower)
    if policy_charon and env_declares_legacy_provider:
        findings.append(_finding(
            "ENV_TEMPLATE_DRIFT",
            "WARNING",
            "O exemplo de ambiente ainda descreve Piper/V7.1 e pode induzir configuração histórica.",
            [".env.example", "production/active_engine_policy.json"],
        ))

    if "somente documentários longos" in readme.lower() and policy_short_window and not lanes_are_explicit:
        findings.append(_finding(
            "README_SURFACE_AMBIGUITY",
            "WARNING",
            "O README declara longform e também expõe o contrato vertical de 60–75 segundos.",
            ["README.md", "production/active_engine_policy.json"],
        ))

    authority_pairs = (
        ("active_engine_version", policy.get("active_engine_version"), immutable_runtime.get("active_engine_version")),
        ("active_engine_profile", policy.get("active_engine_profile"), immutable_runtime.get("active_engine_profile")),
        ("voice_provider", policy.get("voice_provider"), immutable_runtime.get("voice_provider")),
        ("voice_name", voice.get("voice_name"), immutable_runtime.get("voice_name")),
        ("publication_policy", policy.get("publication_policy"), immutable_runtime.get("publication_policy")),
        ("production_enablement", policy.get("production_enablement"), immutable_runtime.get("production_enablement")),
    )
    authority_drift = [
        {"field": field, "policy": policy_value, "immutable": immutable_value}
        for field, policy_value, immutable_value in authority_pairs
        if policy_value != immutable_value
    ]
    if authority_drift:
        findings.append(_finding(
            "AUTHORITY_DRIFT",
            "BLOCKING",
            "A política ativa diverge do núcleo imutável.",
            ["production/active_engine_policy.json", "production/immutable_core_policy_v1.json"],
        ))

    return {
        "schema_version": "because-of-this-canonical-state-audit-1.0",
        "status": "BLOCKED" if any(item["severity"] == "BLOCKING" for item in findings) else "PASS",
        "status_scope": "repository_consistency_only",
        "longform_production": {
            "status": candidate.get("status"),
            "enabled": candidate.get("production_enablement"),
            "render_enabled": candidate.get("render_enablement"),
        },
        "read_only": True,
        "network_started": False,
        "engine_started": False,
        "media_generated": False,
        "publication_started": False,
        "policy_facts": {
            "engine_version": policy.get("active_engine_version"),
            "voice_provider": policy.get("voice_provider"),
            "voice_name": voice.get("voice_name"),
            "render_contract": render,
            "production_enablement": policy.get("production_enablement"),
            "publication_policy": policy.get("publication_policy"),
            "editorial_era": editorial.get("editorial_era"),
        },
        "lane_separation": {
            "status": "PASS" if lanes_are_explicit else "BLOCKED",
            "active_surface": surface,
            "longform_candidate": {
                "policy_id": candidate.get("policy_id"),
                "status": candidate.get("status"),
                "flow": candidate.get("flow"),
                "format": candidate.get("format"),
                "target_duration_seconds": candidate.get("target_duration_seconds"),
                "duration_range_seconds": candidate_duration,
                "voice_profile": candidate_voice.get("profile"),
                "voice_state": candidate_voice.get("state"),
            },
        },
        "authority_drift": authority_drift,
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument(
        "--fail-on-blocked", action="store_true",
        help="Exit 2 on inconsistent repository policy; not a production readiness check.",
    )
    args = parser.parse_args(argv)
    try:
        report = audit_repository(args.repo_root.resolve())
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        report = {
            "schema_version": "because-of-this-canonical-state-audit-1.0",
            "status": "BLOCKED",
            "read_only": True,
            "network_started": False,
            "engine_started": False,
            "media_generated": False,
            "publication_started": False,
            "findings": [{
                "code": "AUDIT_INPUT_ERROR",
                "severity": "BLOCKING",
                "message": str(exc),
                "paths": [],
            }],
        }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 2 if args.fail_on_blocked and report["status"] == "BLOCKED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
