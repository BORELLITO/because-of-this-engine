# Qwen V2 — runtime local do Varginha 0001

Este documento cria um local único e verificável para o runtime Qwen V2. Ele
não baixa pesos, não chama TTS e não aceita Charon, Onyx ou qualquer fallback.

## Diretório padrão

```text
~/.cache/because-of-this/qwen-v2/
├── runtime.json
├── runner.py                 # runner local autorizado
├── model/                    # arquivo/modelo com o SHA declarado no perfil
├── tokenizer/                # tokenizer com o SHA declarado no perfil
├── reference/referencia-aprovada.wav
└── reference/referencia-transcricao.txt
```

Também é possível apontar outro diretório sem alterar o repositório:

```sh
export BECAUSE_OF_THIS_QWEN_V2_ROOT="/caminho/privado/qwen-v2"
```

## Perfil travado

- perfil: `bot-longform-en-us-qwen-v2`
- provider: `qwen3_tts_local`
- modelo: `Qwen/Qwen3-TTS-12Hz-1.7B-Base`
- revisão: `fd4b254389122332181a7c3db7f27e918eec64e3`
- modelo SHA-256: `38fc7fc51c5e776e840414b6fd443962e9411b9654888fd7913e4da643cb857c`
- tokenizer SHA-256: `836b7b357f5ea43e889936a3709af68dfe3751881acefe4ecf0dbd30ba571258`
- referência WAV SHA-256: `222b46c124e27b50dddbb1d8792fb4a179a038435d35c9905fe7ad7f87d1a596`
- transcrição SHA-256: `f378c1d239d5c38bbe9cf955faf1257d8eba97af8e3c322cd1b68ac6fe9985e7`

O ZIP privado de trava contém a referência e a transcrição, mas **não contém**
os pesos nem o runner. Não publique nem versione esses arquivos privados.

## Manifesto mínimo

Crie `runtime.json` apenas depois de colocar os arquivos no diretório privado:

```json
{
  "profile": "bot-longform-en-us-qwen-v2",
  "provider": "qwen3_tts_local",
  "model_id": "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
  "model_revision": "fd4b254389122332181a7c3db7f27e918eec64e3",
  "fallback": false,
  "production_enablement": false,
  "publication_enablement": false,
  "runner": {"path": "runner.py", "sha256": "<sha256 do runner>"},
  "model": {"path": "model/model.safetensors", "sha256": "<sha256 travado>"},
  "tokenizer": {"path": "tokenizer/tokenizer.json", "sha256": "<sha256 travado>"},
  "reference_audio": {"path": "reference/referencia-aprovada.wav", "sha256": "222b46c124e27b50dddbb1d8792fb4a179a038435d35c9905fe7ad7f87d1a596"},
  "reference_transcript": {"path": "reference/referencia-transcricao.txt", "sha256": "f378c1d239d5c38bbe9cf955faf1257d8eba97af8e3c322cd1b68ac6fe9985e7"}
}
```

> O identificador usa `model_id`; o objeto `model` aponta para o artefato físico.
> Não confunda os dois campos.

```json
{
  "model_id": "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
  "model": {"path": "model/model.safetensors", "sha256": "<sha256 travado>"}
}
```

## Verificação

```sh
python -m production.qwen_v2_runtime_preflight
python -m unittest tests.test_qwen_v2_runtime_preflight
```

Resultado esperado antes de disponibilizar o runtime: `BLOCKED`, listando os
arquivos ausentes. O resultado `READY_FOR_MANUAL_QWEN_PREFLIGHT` apenas confirma
arquivos e hashes; ainda não gera voz nem autoriza produção.
