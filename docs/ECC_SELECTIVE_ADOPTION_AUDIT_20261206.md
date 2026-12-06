# Auditoria de adoção seletiva do ECC — 2026-12-06

## Estado da decisão

**Status:** IMPLEMENTADO, TESTADO E VALIDADO
**Escopo:** adotar apenas princípios úteis do ECC, sem instalar o ECC, duplicar o motor ou ativar execução externa.
**Branch:** `audit/ecc-selective-adoption-20261206`
**Produção/TTS/render/Drive/publicação:** não executados.

## Conclusão executiva

O ECC não deve ser instalado integralmente. O motor já possui estado canônico, agentes especializados, receipts, hashes, gates fail-closed, revisão e controles de custo. O ganho de maior impacto foi tornar explícita a separação entre duas superfícies que estavam sendo lidas como uma só.

## Conflito corrigido

| Superfície | Papel atual | Formato/voz | Permissão |
|---|---|---|---|
| `production/longform_candidate_policy_v1.json` | Candidata editorial Varginha | Longform, Qwen V2, 8–10 min | Preflight somente; produção bloqueada |
| `production/active_engine_policy.json` | Compatibilidade histórica V2.1 | Curto vertical, Gemini TTS/Charon | Regressão/preview isolado; não é autoridade editorial |

As duas políticas agora têm classificação de lane, autoridade e regra de não-importação entre superfícies. Isso elimina a ambiguidade sem trocar silenciosamente o provider protegido pelo núcleo imutável e sem quebrar a suíte histórica.

## Arquivos ajustados

- `production/longform_candidate_policy_v1.json`: contrato explícito da candidata longform/Qwen V2, com duração, recibo mestre obrigatório, fallback proibido e bloqueios de produção.
- `production/active_engine_policy.json`: classificada como `HISTORICAL_COMPATIBILITY_ONLY` e retirada da seleção de novos longforms.
- `production/immutable_core_policy_v1.json`: hash da política ativa atualizado para refletir a alteração autorizada.
- `production/canonical_state_audit_v1.py`: auditoria read-only passa a verificar a separação das lanes, drift de ambiente, autoridade e documentação.
- `README.md`, `README_PT.md`, `AGENTS.md` e `.env.example`: documentação reconciliada para não apresentar a superfície histórica como direção editorial atual.
- `tests/test_canonical_state_audit_v1.py`: prova que o repositório passa sem findings e sem iniciar rede, engine, mídia ou publicação.

## Evidências de validação

- Auditoria read-only: `PASS`, `lane_separation=PASS`, `authority_drift=[]`, `findings=[]`.
- Testes do auditor: **2 PASS**.
- Testes V2.1: **195 PASS**.
- Testes Varginha/preflight: **8 PASS**.
- `python -m py_compile production/*.py`: **PASS**.
- `git diff --check`: **PASS**.
- Engine, rede, TTS, render, Drive e publicação: **não executados**.

## Limites preservados

O recibo `NARRATION_MASTER` Qwen V2 ainda não foi produzido nesta etapa. Portanto, a candidata longform continua `BLOCKED_FOR_PRODUCTION`. Nenhuma alteração autoriza gasto, chamada externa, publicação ou merge automático.

## Rollback

Fechar o PR ou reverter os commits da branch restaura `main`; a branch de trabalho permanece separada e o PR não deve ser mesclado sem revisão humana e checks do núcleo imutável.

## Próximo passo de maior impacto

Manter o PR em rascunho, revisar os checks do GitHub e, em etapa separada, produzir somente o teste técnico Qwen V2 exigido pelo contrato, com receipt completo. Não promover a candidata para produção antes desse gate.
