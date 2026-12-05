# Qwen V2 — runtime privado do Varginha 0001

Este documento define onde o runtime local deve ficar e como verificar sua
integridade. A verificação é somente de localização e hashes: ela não baixa
modelos, não executa o runner, não chama TTS, não gera áudio e não autoriza
produção ou publicação.

O escopo é exclusivamente `varginha-0001`, longform documental 16:9. A
política global da Engine V2.1 continua preservada; esta exceção controlada
não substitui Charon globalmente. Não é permitido usar Onyx, Charon ou
fallback silencioso neste lock.

## Diretório privado

Por padrão, use:

```text
~/.cache/because-of-this/qwen-v2/
├── runtime.json
├── runner.py                 # ou outro arquivo declarado no manifesto
├── model/                    # arquivo ou diretório do modelo
├── tokenizer/                # arquivo ou diretório do tokenizer
└── reference/
    ├── referencia-aprovada.wav
    └── referencia-transcricao.txt
```

É possível apontar para outro diretório privado sem alterar o código:

```bash
export BECAUSE_OF_THIS_QWEN_V2_ROOT=/caminho/privado/qwen-v2
```

O ZIP do piloto fornece a referência de voz e a transcrição aprovadas, mas
não contém pesos, tokenizer, runner nem `NARRATION_MASTER`. Portanto, possuir
o ZIP não significa que o runtime esteja pronto.

## Perfil travado

O preflight exige exatamente:

- perfil: `bot-longform-en-us-qwen-v2`;
- provider: `qwen3_tts_local`;
- modelo: `Qwen/Qwen3-TTS-12Hz-1.7B-Base`;
- revisão: `fd4b254389122332181a7c3db7f27e918eec64e3`;
- `fallback`, `production_enablement` e `publication_enablement`: `false`;
- episódio: `varginha-0001`;
- escopo: `longform_documentary_16x9`;
- duração contratual: entre 480 e 600 segundos.

Os hashes travados são:

```text
model       38fc7fc51c5e776e840414b6fd443962e9411b9654888fd7913e4da643cb857c
tokenizer   836b7b357f5ea43e889936a3709af68dfe3751881acefe4ecf0dbd30ba571258
reference   222b46c124e27b50dddbb1d8792fb4a179a038435d35c9905fe7ad7f87d1a596
transcript  f378c1d239d5c38bbe9cf955faf1257d8eba97af8e3c322cd1b68ac6fe9985e7
```

Modelo e tokenizer podem ser arquivos ou diretórios. Para diretórios, o
manifesto deve usar `hash_mode: "tree"`; o hash é determinístico e inclui o
caminho relativo e o SHA-256 de cada arquivo. Symlinks são recusados para
impedir que um manifesto escape do diretório privado.

## Manifesto

Copie `docs/QWEN_V2_RUNTIME_MANIFEST.example.json` para `runtime.json` e
substitua somente os valores `<sha256-do-runner>` e os caminhos que realmente
existirem. Cada artefato precisa de um SHA-256 coerente com seu conteúdo.

O runner é apenas declarado (`python_script`, `python_module` ou `binary`); o
preflight nunca o executa.

## Verificação segura

Na raiz do repositório:

```bash
python -m production.qwen_v2_runtime_preflight
python -m unittest tests.test_qwen_v2_runtime_preflight
```

Resultados:

- `BLOCKED`: manifesto ausente, artefato ausente, hash incorreto, escopo
  incompatível, symlink ou qualquer violação do lock. Não usar voz alternativa.
- `READY_FOR_MANUAL_QWEN_PREFLIGHT`: somente o local e os hashes passaram. Isso
  ainda não gera áudio, não aprova a voz e não libera produção.

Após um resultado READY, a próxima barreira continua sendo manual e separada:
`NARRATION_MASTER` revisado, hash do roteiro V4.2, receipt técnico do áudio,
duração final de 8–10 minutos e aprovação humana. Sem essas evidências, o
estado permanece `HOLD`/`BLOCKED` conforme a causa.

## Recuperação do ambiente original do Gordão

Se o runtime foi usado em outro computador ou container, execute nele o scanner
somente leitura antes de baixar qualquer coisa:

```bash
python -m production.qwen_v2_recovery_scan --root "/caminho/do/cache"
```

Para verificar hashes dos candidatos encontrados, use `--hash`. Isso lê os
arquivos e pode consumir tempo em pesos de vários gigabytes:

```bash
python -m production.qwen_v2_recovery_scan --root "/caminho/do/cache" --hash
```

O scanner procura pesos `model.safetensors`, tokenizer, runners e receipts em
raízes explicitamente informadas ou em caches locais conhecidos. Ele não usa
rede, não importa o runner, não copia arquivos e não gera TTS. Um resultado
`NOT_FOUND` nesse ambiente significa apenas que aquela raiz foi varrida; não
prova que o arquivo foi apagado de outros ambientes.

Esta execução precisa ocorrer no computador ou container original do Gordão;
executá-la no workspace do ChatGPT apenas verifica o workspace do ChatGPT.
