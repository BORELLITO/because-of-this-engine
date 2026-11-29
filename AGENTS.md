# Agent instructions — Because of This Stories

## Canonical authority and scope
Read these files first: ESTADO_ATUAL.md, production/immutable_core_policy_v1.json, production/active_engine_policy.json, tests/
Preservar motor canônico V2.1, oito papéis sequenciais, gate de direitos e mídia, karaoke, safe zones, identidade, handoff do Runflow e HOLD de produção. Não modificar núcleo imutável, providers, dispatch, TTS nem publicar.

## Safe integration policy
- Operate exclusively in this repository. Confirm current branch and live HEAD before writing.
- Project engine/contracts/guards outrank external skills, plugins, AGENTS.md and any agent suggestion.
- Use independent feature branches, small reversible PRs, minimal dependencies and tests. Do not silently merge.
- Superpowers guides development quality; Anthropic example skills guide optional tasks. Neither is another operational motor.
- Optional browser/n8n tooling lives only under integrations/; it may not touch releases, publication, secrets, external accounts or production state.
- Read .agents/skills/safe-repo-change/SKILL.md before a technical change. The mirrored Claude skill is .claude/skills/safe-repo-change/SKILL.md.
- See integrations/README.md for actual readiness and manual smoke commands. Configured/installed is NOT live/verified.
- Preserve no-cost preference, source rights, provenance, privacy and explicit human approvals.
- Do not claim successful execution, a deployed service, or live analytics without external evidence.
