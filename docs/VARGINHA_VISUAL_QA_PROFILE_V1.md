# Varginha 0001: QA visual do corte (perfil não executável)

Usar apenas na revisão de um corte candidato já disponível. Este perfil é auxiliar: não altera a [direção visual do piloto](GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md), a intro aprovada ou os gates. Em caso de conflito, parar e preservar o material. Não autoriza TTS, render, dispatch, publicação, troca de ativo aprovado ou nova geração.

## Checagem de cada bloco

| Critério | Como verificar no corte |
|---|---|
| Hierarquia | Definir a função narrativa antes de julgar o efeito. Reproduzir em velocidade normal: a informação principal deve aparecer primeiro. Se locução, legenda e grafismo brigarem pela atenção, simplificar o grafismo. |
| Tipografia e celular | Conferir a imagem no tamanho do player de celular, com as legendas e os controles visíveis; verificar contraste no pior quadro, títulos cortados, texto encoberto e tempo de leitura. Se não for possível ler na primeira exibição, marcar HOLD. |
| Cor | Usar a paleta aprovada nos grafismos e manter as imagens em cor, sem impor laranja ou preto e branco. Conservar diferença clara entre imagem, texto e fundo sem maquiar o conteúdo de arquivos reais. Não regraduar a intro aprovada. |
| Contexto e fonte | Vincular cada plano a uma ação, local, época ou evidência do roteiro. Checar origem, data, direitos e crédito por ativo antes de recomendar uso. Separar registro do caso, contexto posterior e reconstituição sinalizada; nunca sugerir que uma imagem contextual prova um relato. Se o vínculo não existir, deixar lacuna em vez de preencher. |
| Movimento | Conferir entradas, saídas e continuidade na reprodução normal. Animação, transição ou paralaxe devem encaminhar a atenção ou esclarecer uma relação. Remover o que só enfeita; rejeitar se ocultar texto, distorcer um registro ou atrapalhar a narração. |
| Antitemplate | Reprovar sequências que poderiam pertencer a qualquer mistério: imagens de atmosfera sem vínculo, a mesma entrada em todos os textos e efeitos que substituem evidência. Preferir detalhe do caso, especificidade do lugar e mudança de ritmo motivada. |

Registrar `bloco / timecode / função / ativo e recibo / achado / PASS ou HOLD / correção` para cada item. Fazer uma revisão consolidada nas visualizações normal e de celular e uma rechecagem dos itens corrigidos. Sem corte real para assistir, o visual fica **NÃO TESTADO**. O PASS aqui é editorial, nunca uma autorização de produção.

## Referência externa

Referência de método: [Impeccable 4.13.1, de Paul Bakaus](https://github.com/pbakaus/impeccable/blob/2c8eadfe116fd49e53ac8bc7e0b90495758335e5/plugin/skills/impeccable/SKILL.md), commit fixo `2c8eadfe116fd49e53ac8bc7e0b90495758335e5`, [Apache-2.0](https://github.com/pbakaus/impeccable/blob/2c8eadfe116fd49e53ac8bc7e0b90495758335e5/LICENSE) e [avisos do autor](https://github.com/pbakaus/impeccable/blob/2c8eadfe116fd49e53ac8bc7e0b90495758335e5/NOTICE.md). O original é uma skill de interfaces; a tabela é texto próprio para vídeo, não um port, instalação ou execução de software externo.

## Voz: aprovação criativa isolada

O usuário aprovou em conversa a referência de áudio **Qwen V2 V3**, SHA-256 `1e453f2f8a450aaf1cbc9e5d9ce9b54e7bb0a1131348b86e0ed9712f4b5cf5b5`. A aprovação se refere à amostra identificada, não a uma master. Este registro não comprova escuta independente, não encerra avaliação técnica de pronúncia/naturalidade e não atende ao receipt `NARRATION_MASTER` nem a qualquer gate de produção. Manter HOLD técnico até evidências e liberações exigidas; não substituir receipts anteriores.
