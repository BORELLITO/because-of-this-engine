# Qwen V2 — contrato do artifact privado de referência

Este contrato permite entregar os dois arquivos aprovados ao workflow sem
commitá-los no repositório público. O artifact deve ser criado em uma execução
do próprio `BORELLITO/because-of-this-engine` e conter somente:

```text
reference/
├── referencia-aprovada.wav
└── referencia-transcricao.txt
```

## Hashes obrigatórios

- `reference/referencia-aprovada.wav`: SHA-256
  `222b46c124e27b50dddbb1d8792fb4a179a038435d35c9905fe7ad7f87d1a596`
- `reference/referencia-transcricao.txt`: SHA-256
  `f378c1d239d5c38bbe9cf955faf1257d8eba97af8e3c322cd1b68ac6fe9985e7`

O WAV aprovado é PCM16, mono, 24 kHz e 14,160 s. Qualquer divergência
mantém o runtime em `BLOCKED`; não há substituição automática.

## Recebimento

O workflow `.github/workflows/qwen-v2-runtime-materialize.yml` aceita,
somente por `workflow_dispatch`:

- `reference_run_id`: ID da execução que possui o artifact;
- `reference_artifact_name`: nome exato do artifact.

O download usa `actions/download-artifact` pinado no commit oficial da versão
4.3.0 e o token do próprio GitHub. O artifact precisa pertencer ao mesmo
repositório. O job não executa TTS.

Depois do recebimento, o workflow recalcula os hashes e só pode declarar
`READY_FOR_MANUAL_QWEN_PREFLIGHT` quando modelo, tokenizer, runner, WAV e
transcrição estiverem presentes e coerentes.

## Governança

- **IMPLEMENTADO:** caminho de recebimento seguro por artifact privado do GitHub
  Actions, sem publicar áudio no código-fonte.
- **TESTADO:** o caminho padrão sem referência continua produzindo
  `HOLD_MISSING_APPROVED_REFERENCE`; o hash gate existente permanece obrigatório.
- **VALIDADO:** a Engine V2.1, a fila serial, o lock longform e Qwen V2 sem
  fallback não são alterados.
- **APROVADO:** somente o contrato técnico de recebimento; não é aprovação de
  narração master.
- **HOLD:** criar/ disponibilizar o artifact privado de referência.
- **BLOCKED:** TTS, render, publicação e merge até o preflight manual e os demais
  receipts passarem.
