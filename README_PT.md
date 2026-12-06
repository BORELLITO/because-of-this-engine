# BECAUSE OF THIS — Motor Canônico V2.1

> **Direção editorial atual:** documentários longos sobre mistérios brasileiros, em inglês americano. O piloto de Varginha é a candidata editorial atual e continua bloqueado para produção até existir o recibo mestre real da narração Qwen V2 e os gates manuais.

## Duas superfícies explícitas

O repositório mantém duas superfícies de política, separadas de propósito:

1. `production/longform_candidate_policy_v1.json` é a candidata editorial atual: Varginha, longform, referência Qwen V2, aproximadamente nove minutos, somente preflight, sem habilitação de produção/TTS/render/publicação.
2. `production/active_engine_policy.json` é a superfície histórica de compatibilidade: contrato curto testado com Gemini TTS/Charon. Ela serve apenas para regressão e preview histórico, não é autoridade editorial para novos longforms e não pode importar ou exportar estado entre as superfícies.

A separação é intencional. A política histórica continua protegida pelos checks do núcleo imutável; a candidata longform não substitui silenciosamente esse runtime nem afirma que já existe um master Qwen.

## Autoridade canônica

- Contrato editorial: `docs/GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md`
- Política candidata atual: `production/longform_candidate_policy_v1.json`
- Política histórica de compatibilidade: `production/active_engine_policy.json`
- Entrypoint: `production/canonical_entrypoint.py`
- Guard de singleton: `production/v21_singleton_guard.py`
- Política imutável: `production/immutable_core_policy_v1.json`

## Regras permanentes

- Sem fallback silencioso, substituição de provedor, motor paralelo ou importação entre superfícies.
- Produção, TTS, renderização, gravações no Drive e publicação continuam desabilitados sem gates reais e aprovação humana.
- A candidata Qwen V2 exige recibo real de `NARRATION_MASTER` com provedor, modelo, voz, parâmetros, hashes do roteiro/áudio, probe técnico e duração.
- A superfície curta histórica não é rota para novos episódios longform de Varginha.
- O custo padrão continua zero; este repositório não autoriza gastos externos.

## Auditoria somente leitura

```bash
PYTHONPATH=. python production/canonical_state_audit_v1.py \
  --repo-root . \
  --fail-on-blocked
```

A auditoria não inicia o motor, chama provedor, gera mídia, acessa Drive nem publica.

## Validação

```bash
PYTHONPATH=. python -m unittest discover -s tests -p 'test_v21*.py' -v
PYTHONPATH=. python -m unittest discover -s tests -p 'test_varginha*.py' -v
PYTHONPATH=. python -m unittest discover -s tests -p 'test_canonical_state_audit_v1.py' -v
PYTHONPATH=. python -m py_compile production/*.py
```

Qualquer gate bloqueado é uma parada fail-closed intencional. Preview ou relatório nunca equivalem a aprovação editorial ou autorização de publicação.
