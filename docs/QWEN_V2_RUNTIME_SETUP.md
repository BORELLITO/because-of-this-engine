# Qwen V2 — runtime privado do Varginha 0001

Este documento define onde o runtime privado deve ser disponibilizado no workspace do GitHub Actions e como verificar sua
integridade. A verificação é somente de localização e hashes: ela não baixa
modelos, não executa o runner, não chama TTS, não gera áudio e não autoriza
produção ou publicação.

O escopo é exclusivamente `varginha-0001`, longform documental 16:9. A
política global da Engine V2.1 continua preservada; esta exceção controlada
não substitui Charon globalmente. Não é permitido usar Onyx, Charon ou
fallback silencioso neste lock.

## Layout no workspace do GitHub Actions

O único layout operacional é o diretório preparado pelo Runflow Mestre:

```text
artifacts/qwen-v2/
├── runtime.json
├── runner.py                 # ou outro arquivo declarado no manifesto
├── model/                    # arquivo ou diretório do modelo
├── tokenizer/                # arquivo ou diretório do tokenizer
└── reference/
    ├── referencia-aprovada.wav
    └── referencia-transcricao.txt
```

O gate aceita esse root somente quando ele está dentro de GITHUB_WORKSPACE
e a execução pertence a BORELLITO/because-of-this-engine. Diretórios locais,
Gordão, Hermes, computador pessoal e runners externos não fazem parte do
procedimento atual. A variável BECAUSE_OF_THIS_QWEN_V2_ROOT não provisiona
runtime no GitHub e não é usada pelo Runflow Mestre.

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

O manifesto canônico usa os arquivos `model/model.safetensors` e
`tokenizer/model.safetensors` com `hash_mode: "file"`. Os hashes travados
`38fc…` e `836b…` são os SHA-256 dos arquivos públicos correspondentes,
não hashes de diretório. O preflight continua aceitando diretórios com
`hash_mode: "tree"` para outros pacotes, mas o exemplo oficial deste episódio
deve permanecer no modo `file` para não transformar um hash de arquivo em hash
de árvore. Symlinks são recusados para impedir que um manifesto escape do
diretório privado.

## Manifesto

Copie `docs/QWEN_V2_RUNTIME_MANIFEST.example.json` para `runtime.json` e
substitua somente os valores `<sha256-do-runner>` e os caminhos que realmente
existirem. Cada artefato precisa de um SHA-256 coerente com seu conteúdo.

O runner é apenas declarado (`python_script`, `python_module` ou `binary`); o
preflight nunca o executa.

O template versionado `docs/QWEN_V2_RUNNER.example.py` implementa a interface local oficial do Qwen3-TTS para voice clone. Ele é fail-closed: exige o manifesto, verifica os caminhos e hashes, força modo offline, exige dispositivo explícito e não contém fallback de voz. Ele não é executado por este PR e não substitui os pesos, tokenizer, áudio de referência ou transcrição reais.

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

## Provisionamento pelo próprio GitHub Actions

O Runflow Mestre possui um caminho único e opcional para receber o runtime a
partir de um artefato de outra execução do mesmo repositório. Ele não consulta
Gordão, máquina local, URL externa ou outro motor.

Configure as duas variáveis do repositório somente quando existir um artefato
autorizado e verificável:

```text
QWEN_V2_RUNTIME_RUN_ID
QWEN_V2_RUNTIME_ARTIFACT_NAME
```

O artefato deve conter diretamente runtime.json, o runner, os pesos, o
tokenizer, a referência WAV e a transcrição, exatamente conforme o manifesto.
O Runflow usa actions/download-artifact com o token do próprio GitHub e
deposita o conteúdo em artifacts/qwen-v2/; em seguida, o
qwen_v2_github_gate.py valida repositório, workspace, manifesto e hashes.
Nenhum runner é executado nessa etapa.

Se as variáveis não existirem, o download é pulado e o gate retorna
BLOCKED. Se o artefato estiver errado, incompleto ou adulterado, o
preflight também retorna BLOCKED. Não há fallback silencioso. A criação ou
o preenchimento do artefato continua sendo uma etapa autorizada separadamente;
este PR não baixa pesos, não gera TTS e não consome recursos de execução.

## Política da dependência de artefatos

O Runflow fixa `actions/download-artifact` no commit oficial
`d3f86a106a0bac45b974a628896c90dbdf5c8093` (v4.3.0), já validado pelo CI.
A série v8 não é adotada automaticamente: a release oficial documenta mudanças
de comportamento e falha padrão em divergência de hash. Qualquer upgrade exige
PR separado, teste do workflow de recebimento e confirmação de que o layout
`artifacts/qwen-v2/` continua idêntico.

## Motor único no GitHub

O GitHub é a única autoridade do projeto e a única superfície operacional. Não
há dependência de Gordão, Hermes, computador local ou runner externo para
consultar estado, validar o runtime ou executar o Runflow.

O preflight e os gates futuros devem rodar em workflows do próprio repositório,
sempre em branch/PR, com fila serial, lock longform e evidência persistida no
GitHub. Pesos e arquivos privados não devem ser commitados no repositório sem
uma decisão explícita de armazenamento seguro; até existir uma forma aprovada
de disponibilizá-los ao workflow, o estado permanece `HOLD`/`BLOCKED`.

O preflight não baixa artefatos automaticamente, não executa runner e não usa
fallback. Ele só pode retornar READY quando o workflow tiver recebido o
manifesto e todos os artefatos compatíveis dentro da execução controlada.
