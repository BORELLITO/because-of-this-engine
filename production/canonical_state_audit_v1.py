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
    immutable_path = repo_root / "production" / "immutable_core_policy_v1.json"
    state_path = repo_root / "ESTADO_ATUAL.md"
    readme_path = repo_root / "README.md"
    env_path = repo_root / ".env.example"

    policy = _read_json(policy_path)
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

    if longform_state and policy_short_window:
        findings.append(_finding(
            "EDITORIAL_FORMAT_CONFLICT",
            "BLOCKING",
            "O estado atual declara longform, mas a política ativa mantém janela de 60–75 segundos.",
            ["ESTADO_ATUAL.md", "production/active_engine_policy.json"],
        ))

    if qwen_state and policy_charon:
        findings.append(_finding(
            "VOICE_PROFILE_CONFLICT",
            "BLOCKING",
            "O estado atual registra Qwen V2 como referência vigente, mas a política ativa declara Gemini/Charon.",
            ["ESTADO_ATUAL.md", "production/active_engine_policy.json"],
        ))

    if policy_charon and ("piper" in env_example.lower() or "v7.1" in env_example.lower()):
        findings.append(_finding(
            "ENV_TEMPLATE_DRIFT",
            "WARNING",
            "O exemplo de ambiente ainda descreve Piper/V7.1 e pode induzir configuração histórica.",
            [".env.example", "production/active_engine_policy.json"],
        ))

    if "somente documentários longos" in readme.lower() and policy_short_window:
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
        "authority_drift": authority_drift,
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--fail-on-blocked", action="store_true")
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
