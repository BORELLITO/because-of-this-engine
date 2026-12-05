# Qwen V2 — recibo de fonte pública verificada

Data da verificação: 2026-12-05

## Evidência encontrada

A fonte oficial do modelo travado é:

- Modelo: `Qwen/Qwen3-TTS-12Hz-1.7B-Base`
- Repositório oficial: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Revisão exibida pela fonte: `fd4b254`
- Revisão canônica completa do projeto: `fd4b254389122332181a7c3db7f27e918eec64e3`
- Tamanho público indicado: aproximadamente 4,54 GB
- Licença exibida: Apache-2.0

A documentação oficial do Qwen confirma:

- o modelo Base é a variante para voice clone;
- o carregamento pode usar um diretório local já baixado;
- o tokenizer `Qwen3-TTS-Tokenizer-12Hz` é um artefato separado;
- o carregamento automático por nome de modelo não deve ser usado pelo Runflow deste projeto.

## O que foi verificado

- **IMPLEMENTADO:** origem pública oficial localizada para a revisão já travada no contrato.
- **TESTADO:** página oficial do modelo e documentação oficial do Qwen acessíveis na data indicada.
- **VALIDADO:** a revisão pública corresponde à revisão travada e os SHA-256 públicos de `model.safetensors` e do tokenizer coincidem com os valores travados do contrato.
- **APROVADO:** nenhuma aprovação nova de áudio ou produção.
- **HOLD:** pesos, tokenizer, áudio de referência, transcrição e hash do runner ainda não estão no artefato GitHub.
- **BLOCKED:** TTS, render, publicação, gasto e merge.

## Limites desta evidência

Esta verificação não baixou os 4,54 GB, não calculou hashes locais do pacote completo e não executou o runner. A fonte pública confirma os hashes dos dois arquivos de modelo; os artefatos de referência e o runner ainda exigem verificação após a obtenção do pacote:

- modelo (SHA-256 público confirmado): `38fc7fc51c5e776e840414b6fd443962e9411b9654888fd7913e4da643cb857c`
- tokenizer (SHA-256 público confirmado): `836b7b357f5ea43e889936a3709af68dfe3751881acefe4ecf0dbd30ba571258`
- áudio de referência: `222b46c124e27b50dddbb1d8792fb4a179a038435d35c9905fe7ad7f87d1a596`
- transcrição: `f378c1d239d5c38bbe9cf955faf1257d8eba97af8e3c322cd1b68ac6fe9985e7`

## Próxima operação autorizável

Obter o modelo e o tokenizer oficiais na revisão exata, calcular os hashes e comparar com o contrato. Se qualquer hash divergir, abrir alteração separada para revisar o lock; não substituir silenciosamente o modelo.
