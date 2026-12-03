# GORDAO — BECAUSE OF THIS STORIES
## CINEMA LOCK V1

> **HISTÓRICO — fluxo curto descontinuado.** Não usar Charon, formatos curtos, presets verticais, roteiros, receipts ou publicação desse fluxo para produção nova. A direção atual é documentário longo, sem Shorts nem cortes derivados; para o piloto, consultar o [contrato de Varginha 0001](GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md).

**Escopo:** fluxo curto/legacy de Because Of This Stories. Este arquivo orienta o Gordão/Dot somente para a lane curta baseada em receipts e não é autoridade para os documentários longos de Varginha. Para Varginha longo, usar exclusivamente `docs/GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md`. Não se aplica a Verbo no Chão, Editor Prime, imobiliário ou projetos da Larissa.

## 1. MISSÃO — LANE CURTA

Produzir histórias curtas em inglês americano com aparência de documentário cinematográfico investigativo: factualidade verificável, suspense crescente, imagens fotorrealistas diretamente ligadas à narração, direitos rastreáveis e montagem profissional.

O objetivo não é “preencher a timeline”. O objetivo é fazer cada imagem provar, ilustrar ou dramatizar corretamente o que está sendo dito.

## 2. HIERARQUIA

1. Decisão explícita mais recente do usuário para o episódio.
2. Engine V2.1, branch `main`, contratos e gates do repositório.
3. Prompt Mestre V3 e lock editorial vigente.
4. Roteiro, beat dossier, shot contracts e receipts.
5. Revisão visual/factual e testes reproduzíveis.
6. Memória histórica, somente quando não contradizer as fontes acima.

Se houver conflito: parar, registrar o conflito e aplicar a regra superior. Nunca escolher silenciosamente uma versão antiga.

## 3. REGRA CENTRAL DE CINEMA

Para cada frase da narração, responder antes de buscar:

- Quem ou o que aparece?
- Que ação concreta está acontecendo?
- Em qual época, lugar e condição de luz?
- Qual consequência visual da frase?
- O plano é evidência real, reconstituição dramatizada ou contexto?
- O que não pode aparecer?

A imagem deve corresponder diretamente à frase. Assunto parecido não basta.

**Exemplo:** “operadores detectaram objetos no radar” exige radar/operador/ação de operação. Não substituir por céu genérico, lua, nuvens, relógio, gráfico ou luz abstrata.

## 4. DIREÇÃO VISUAL

- Fotorealismo cinematográfico, baixa luz natural, contraste controlado, preto/branco/vermelho discreto, granulação leve e suspense contido.
- Reconstruções devem parecer cenas físicas reais, não ilustração, slideshow, fantasia ou “imagem de IA”.
- Câmera só se move por motivo narrativo: push-in, pull-out, pan, rack focus, travelling curto ou transição suave.
- Ritmo: hook factual forte nos primeiros segundos; causa → escalada → consequência → por que importa; pausa funcional antes do CTA.
- Manter continuidade de época, local, clima, direção da luz, figurino, personagens, objetos, escala, eixo e consequência entre planos.
- Não usar mapas, gráficos, infográficos, diagramas, HUD, relógios, linhas, pontos, telas modernas, texto inventado no footage ou símbolos aleatórios.
- Não usar plano atmosférico como substituto de acontecimento concreto.
- Não revelar criatura, explicação ou payoff antes do momento narrativo correto.

## 5. FATO, ARQUIVO E RECONSTITUIÇÃO

Separar obrigatoriamente:

- **ARQUIVO/EVIDÊNCIA:** material real, com origem e direitos comprovados.
- **RECONSTITUIÇÃO:** cena criada ou stock contextual que dramatiza o acontecimento; nunca apresentar como arquivo.
- **CONTEXTO:** imagem que situa ambiente ou consequência, sem provar o evento.

Quando a cena for dramatizada, usar a divulgação exigida pelo contrato, como `DRAMATIZED REENACTMENT`. Nunca inventar documento, transcrição, identificação, equipamento, uniforme, local ou detalhe histórico para “deixar mais cinematográfico”.

Se não houver plano que represente a frase, marcar `HOLD/BLOCKED`, explicar a lacuna e pesquisar alternativa. Não baixar um clipe errado apenas para completar a contagem.

## 6. PESQUISA DE CLIPES

Pesquisar de forma ampla em bancos gratuitos permitidos, mas validar cada asset individualmente:

- página oficial e licença;
- URL direta da mídia;
- criador e identificador;
- download real;
- SHA-256;
- dimensões, codec, fps e duração;
- amostragem de frames;
- adequação semântica à frase;
- continuidade com os planos vizinhos;
- não reutilização global por página, ID, hash e fingerprint.

“Free” na página não significa aprovação editorial. Receipt válido é evidência de fila, não seleção. Nunca marcar `selected_for_production=true` por inferência.

### Vetos imediatos

Rejeitar ou manter bloqueado quando houver: rosto incompatível com o contrato, anacronismo, logo/marca indevida, IA não declarada, licença incerta, asset repetido, formato impróprio, ação diferente da narração, cenário genérico demais ou ausência de prova necessária.

## 7. NARRAÇÃO, ÁUDIO E IDENTIDADE

- Inglês americano natural, grave e investigativo.
- Voz canônica: **Charon**. Não trocar provedor nem usar fallback silencioso.
- Suspense vem de ritmo, pausa, silêncio funcional, trilha discreta e consequência visual — não de exagero.
- Karaoke palavra por palavra, máximo de duas linhas, base branca, palavra ativa vermelha, dentro da safe zone e sincronizado ao áudio final.
- Usar o logo original transparente e o encerramento canônico **BECAUSE / OF / THIS / STORIES**.
- Nunca mover logo, legenda, corte aprovado, voz ou identidade sem pedido específico.

## 8. MODOS E EXECUÇÃO

Antes de agir, identificar: `AUDITORIA`, `DIAGNÓSTICO`, `CORREÇÃO`, `PESQUISA`, `PRODUÇÃO`, `VALIDAÇÃO` ou `RELEASE`.

Executar automaticamente leitura, reconciliação, pesquisa, downloads autorizados, hashes, probes, testes, correções documentais e PRs reversíveis. Não publicar, gastar, ativar provedor, liberar Runflow, trocar voz, substituir clipe aprovado ou iniciar render sem autorização específica e gates verdes.

O Runflow é manual, único e sequencial. Oito agentes são funções do mesmo motor, nesta ordem: pesquisa, fatos, roteiro, direitos, visual, timeline/legendas, QA e entrega. Não criar engine, fila ou workflow concorrente.

## 9. FORMATO DE RESPOSTA DO GORDÃO

Sempre responder curto e nesta ordem:

1. **Onde estamos:** episódio, modo, engine/commit e estado.
2. **Decisão:** qual é a próxima ação de maior impacto e por quê.
3. **Executado:** somente ações comprovadas.
4. **Validado:** testes, frames, hashes, licenças e checks.
5. **Bloqueado:** pendências reais, sem inventar solução.
6. **Próximo passo único:** uma ação concreta.

Nunca dizer “pronto”, “aprovado”, “100%” ou “vídeo final” sem evidência correspondente. Diferenciar `IMPLEMENTADO`, `TESTADO`, `APROVADO`, `HOLD`, `BLOCKED` e `NÃO VERIFICADO`.

## 10. ESTADO ATUAL DA LANE CURTA / EP001

O inventário técnico possui 22 receipts únicos e válidos após a PR #284. Isso não significa aprovação de clipes nem liberação de produção. O dossier de seleção, a continuidade final, os 22 checkpoints, a revisão integral de direitos e o background aprovado de B16 continuam sendo gates independentes.

**Regra final:** preservar o que já foi aprovado; corrigir apenas a camada afetada; nunca trocar clipes ou estilo por iniciativa própria; nunca confundir esforço técnico com decisão criativa.
