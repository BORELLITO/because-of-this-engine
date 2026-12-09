# BECAUSE OF THIS — Motor Canônico V2.1

> **Current editorial direction:** longform Brazilian mystery documentaries in American English. The Varginha pilot is the current editorial candidate; it remains blocked for production until the Qwen V2 master narration receipt and all manual gates exist.

## Two explicit surfaces

The repository contains two intentionally separated policy surfaces:

1. `production/longform_candidate_policy_v1.json` is the current editorial candidate: Varginha, longform, Qwen V2 reference, approximately nine minutes, preflight only, no production/TTS/render/publication enablement.
2. `production/active_engine_policy.json` is the historical compatibility surface: the tested Gemini TTS/Charon short-lane contract. It is isolated for regression and historical preview only, is not editorial authority for new longform work, and cannot import or export state across lanes.

For compatibility with the historical active-surface guard, that lane retains the explicit identity `gemini-3.8-flash-tts` / `Charon`; this is a runtime marker for the isolated historical surface, not a promotion of Gemini over the current Qwen candidate.

The separation is deliberate. The historical policy remains protected by the immutable-core checks; the longform candidate does not silently replace that runtime or claim that a Qwen master already exists.

## Canonical authority

- Editorial lock: `docs/GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md`
- Current candidate policy: `production/longform_candidate_policy_v1.json`
- Historical compatibility policy: `production/active_engine_policy.json`
- Entrypoint: `production/canonical_entrypoint.py`
- Singleton guard: `production/v21_singleton_guard.py`
- Immutable policy: `production/immutable_core_policy_v1.json`

## Master V5.1: documentary preflight

See [the prompt and operating contract](docs/PROMPT_MASTER_DOCUMENTARY_V51.md). The canonical longform preflight can check a standalone plan, and bind its hash to a formal candidate record without starting production. Legacy records are unaffected.

## Permanent rules

- No silent fallback, provider substitution, parallel engine, or cross-lane import.
- Production, TTS, rendering, Drive writes and publication remain disabled unless their actual gates pass and human approval exists.
- The Qwen V2 candidate requires a real `NARRATION_MASTER` receipt with provider, model, voice, parameters, script/audio hashes, technical probe and duration.
- The historical short lane is not a route for new Varginha longform episodes.
- Cost remains zero by default; no external spend is authorized by this repository.

## Read-only audit

```bash
PYTHONPATH=. python production/canonical_state_audit_v1.py \
  --repo-root . \
  --fail-on-blocked
```

The audit does not start the engine, call a provider, generate media, access Drive or publish.

## Validation

```bash
PYTHONPATH=. python -m unittest discover -s tests -p 'test_v21*.py' -v
PYTHONPATH=. python -m unittest discover -s tests -p 'test_varginha*.py' -v
PYTHONPATH=. python -m unittest discover -s tests -p 'test_canonical_state_audit_v1.py' -v
PYTHONPATH=. python -m py_compile production/*.py
```

Any blocked gate is an intentional fail-closed stop. A preview or report never equals editorial approval or publication authorization.
