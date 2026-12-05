# Qwen V2 — recibo de materialização do runtime

Data: 2026-12-05

## Escopo

Materialização controlada do runtime Qwen V2 para o episódio `varginha-0001`, dentro da Engine V2.1 e do único Runflow GitHub. A operação não executa TTS, não seleciona fallback, não altera clipes, não renderiza e não publica.

## Evidência local verificada

- Modelo: `Qwen/Qwen3-TTS-12Hz-1.7B-Base`
- Revisão: `fd4b254389122332181a7c3db7f27e918eec64e3`
- `model/model.safetensors`: 3.857.413.744 bytes; SHA-256 `38fc7fc51c5e776e840414b6fd443962e9411b9654888fd7913e4da643cb857c`
- `tokenizer/model.safetensors`: 682.293.092 bytes; SHA-256 `836b7b357f5ea43e889936a3709af68dfe3751881acefe4ecf0dbd30ba571258`
- `runner.py`: SHA-256 `5d2eefe80ee180b09127a790a8cf855930ad5fe1dfed787632b758931d65b211`
- `reference/referencia-aprovada.wav`: PCM16 mono 24 kHz, 14,160 s; SHA-256 `222b46c124e27b50dddbb1d8792fb4a179a038435d35c9905fe7ad7f87d1a596`
- `reference/referencia-transcricao.txt`: SHA-256 `f378c1d239d5c38bbe9cf955faf1257d8eba97af8e3c322cd1b68ac6fe9985e7`
- Pacote privado de origem da referência: SHA-256 `7b2fb5c14552f57b156fad8c4c5fca7083169f7319ee29e7e5597ce893ab7068`

Os dois arquivos de referência foram extraídos apenas para verificação local. O repositório `BORELLITO/because-of-this-engine` é público; por isso o WAV privado não foi commitado nem publicado.

## Evidência GitHub

- Workflow: `BECAUSE OF THIS — Materialize locked Qwen V2 runtime`
- Run: `47579418365`
- Artifact: `qwen-v2-runtime-materialized-47579418365`
- Artifact ID: `15958120011`
- Tamanho: 4.230.922.048 bytes
- Digest do ZIP do artifact: `sha256:0a0c27f1d5cb919ffefd4daa3ec6e3e26d5a7c921db29beebb1e71397a0516a4`
- Resultado do job: sucesso técnico na materialização e verificação dos hashes públicos.
- Estado do manifesto: `HOLD_MISSING_APPROVED_REFERENCE`
- Ausentes no artifact GitHub: `reference/referencia-aprovada.wav` e `reference/referencia-transcricao.txt`

O artifact expira em 2026-12-12. Ele não deve ser ligado ao Runflow Mestre enquanto os arquivos privados de referência não estiverem disponíveis por um mecanismo seguro dentro do próprio GitHub Actions.

## Estado de governança

- **IMPLEMENTADO:** pesos, tokenizer, arquivos auxiliares, runner fail-closed e manifesto foram materializados pelo workflow único do GitHub.
- **TESTADO:** hashes do modelo e tokenizer passaram no job `145860196947`; o artifact foi finalizado sem erro.
- **VALIDADO:** a revisão e os SHA-256 coincidem com o lock; o runner exige modo offline, dispositivo explícito e nenhum fallback.
- **APROVADO:** somente o download/materialização técnica e a preservação da referência Qwen V2 já aprovada; isso não aprova narração master.
- **HOLD:** disponibilização segura dos dois arquivos de referência no artifact GitHub e posterior preflight manual.
- **BLOCKED:** TTS, mixagem, captions, timeline, render, publicação, gasto adicional e merge.

## Próximo gate

Disponibilizar os dois arquivos de referência em um artifact privado/seguro do mesmo repositório, sem commit público, apontar `QWEN_V2_RUNTIME_RUN_ID` e `QWEN_V2_RUNTIME_ARTIFACT_NAME` para esse artifact e executar somente o preflight. O Runflow continuará bloqueando automaticamente se qualquer hash, escopo, serialização ou lock divergir.
