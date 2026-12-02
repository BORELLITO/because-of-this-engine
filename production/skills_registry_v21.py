"""Canonical V2.1 skill registry.

Skills are deterministic contracts around the eight canonical agents. They do
not create providers, call models, open network connections, spend money, start
the engine, render media or publish.
"""
from __future__ import annotations

from typing import Any

from production.copilot_analysis_agents_v1 import AGENT_ORDER, AGENT_SPECS


SKILL_REGISTRY = tuple(
    {
        "skill_id": f"because-of-this-v21-{spec.agent_id}",
        "canonical_agent": spec.agent_id,
        "order": spec.order,
        "input_artifacts": ["approved_episode_package", "prior_agent_artifact"],
        "output_artifact": spec.artifact,
        "approval_domain": spec.approval_domain,
        "token_budget": spec.token_budget,
        "execution_mode": "SEQUENTIAL_ISOLATED_ARTIFACT",
        "network_allowed": False,
        "parallel": False,
        "can_start_engine": False,
        "estimated_cost_cents": 0,
    }
    for spec in AGENT_SPECS
)


class SkillRegistryError(ValueError):
    """Raised when the canonical skill layer drifts."""


def validate_skill_registry(
    registry: tuple[dict[str, Any], ...] = SKILL_REGISTRY,
) -> dict[str, Any]:
    errors: list[str] = []
    rows = tuple(registry)
    if len(rows) != len(AGENT_ORDER):
        errors.append(f"exactly {len(AGENT_ORDER)} canonical skills are required")
    agent_ids = [row.get("canonical_agent") for row in rows]
    if agent_ids != list(AGENT_ORDER):
        errors.append("skills must follow the eight-agent canonical order")
    for row in rows:
        agent_id = row.get("canonical_agent")
        try:
            spec = next(item for item in AGENT_SPECS if item.agent_id == agent_id)
        except StopIteration:
            errors.append(f"unknown canonical skill agent: {agent_id}")
            continue
        if row.get("order") != spec.order:
            errors.append(f"skill order mismatch: {agent_id}")
        if row.get("output_artifact") != spec.artifact:
            errors.append(f"skill output mismatch: {agent_id}")
        if row.get("approval_domain") != spec.approval_domain:
            errors.append(f"skill approval domain mismatch: {agent_id}")
        if row.get("token_budget") != spec.token_budget:
            errors.append(f"skill token budget mismatch: {agent_id}")
        for field in ("network_allowed", "parallel", "can_start_engine"):
            if row.get(field) is not False:
                errors.append(f"skill {field} must remain false: {agent_id}")
        if row.get("estimated_cost_cents") != 0:
            errors.append(f"skill cost must remain zero: {agent_id}")
    return {
        "status": "PASS" if not errors else "BLOCKED",
        "skill_count": len(rows),
        "skills": [row.get("skill_id") for row in rows],
        "canonical_agents": agent_ids,
        "execution_mode": "SEQUENTIAL_ISOLATED_ARTIFACT",
        "network_started": False,
        "parallel": False,
        "can_start_engine": False,
        "estimated_cost_cents": 0,
        "errors": errors,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(validate_skill_registry(), ensure_ascii=False, indent=2))
