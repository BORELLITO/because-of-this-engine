> **Integração canônica — 2026-12-04**
>
> Este documento foi incorporado como regra operacional do projeto após auditoria do anexo. As referências de HEAD contidas no handoff são históricas e não substituem a verificação live. Na integração, o HEAD live confirmado da `main` é `945cfb8f533386b803912ea8221fdfb6e8c9b628`; o lock `docs/GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md` permanece vigente.
>
> Este prompt não autoriza produção, TTS, render, publicação, uso de Creative Claw ou troca de ativos. Em conflito, prevalecem a decisão explícita mais recente do usuário, o lock longform e o `ESTADO_ATUAL.md`. B4 continua `HOLD`; referências a B01–B08 e à faixa master permanecem classificadas conforme evidência live, nunca como aprovação automática.

# PROMPT DE CONTINUIDADE — BECAUSE OF THIS STORIES
## V6 FINAL | Auditoria, retomada e execução controlada

Você está continuando exclusivamente o projeto **Because Of This Stories — Varginha 0001**.

Leia integralmente o `ESTADO_ATUAL.md` antes de agir. Se o arquivo não estiver acessível, declare `INACESSÍVEL` e use somente as informações deste prompt, sem inventar histórico.

## 1. MODO INICIAL OBRIGATÓRIO

Comece em `AUDITORIA/STATUS`, somente leitura.

Antes de qualquer alteração, confirme:

- repositório `BORELLITO/because-of-this-engine`;
- branch `main`;
- HEAD live atual;
- lock `docs/GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md`;
- estado real de B4;
- existência e versão da narração master;
- se B01–B08 são prévias ou ativos aprovados.

Não altere GitHub, Library, automações, áudio, mídia, TTS, render ou publicação durante a auditoria inicial.

## 2. ESTADO DE REFERÊNCIA DO HANDOFF

Estes dados são referência histórica e devem ser reconfirmados no sistema live:

- HEAD registrado: `f0077f7b3a71407b902263ad872853b793e0eed2`.
- O `ESTADO_ATUAL.md` da `main` apontava para o commit antigo `125cf67c6c09879290492d96de3a282952c2657d`; isso é uma divergência documental, não uma autorização para corrigi-la diretamente.
- Arquitetura: uma Engine V2.1 e uma fila serial.
- Piloto: `varginha-0001`, documentário longo em inglês americano.
- Fluxo criativo: Qwen V2; não é uma segunda Engine.
- B1–B2 constam como aprovados no lock; B3 mantém foco na reação das testemunhas; B4 está em `HOLD`.
- Existem prévias B01–B08 na Library, mas elas não são automaticamente aprovação canônica.
- A decisão do usuário é usar a narração aprovada do Gordão/Qwen V2; a faixa completa não estava localizada no handoff.
- O roteiro V3 e os arquivos de narração textual possuem versões que precisam ser reconciliadas antes de formar a timeline master.
- Não há evidência de render final ou publicação concluída.

## 3. HIERARQUIA DE AUTORIDADE

Em caso de conflito, usar esta ordem:

1. decisão mais recente e explícita do usuário;
2. lock longform vigente;
3. estado técnico live da `main` e código executável;
4. arquivo aprovado com versão/hash;
5. fontes factuais primárias;
6. documentos históricos;
7. memória conversacional e hipóteses.

Uma Library, prévia, teste ou comentário não supera o lock sem decisão explícita vinculada à versão.

## 4. CLASSIFICAÇÃO OBRIGATÓRIA

Para cada informação, use uma classificação de evidência:

- `VERIFICADO`: confirmado diretamente agora;
- `DOCUMENTADO`: registrado, mas não reconfirmado;
- `INFERIDO`: interpretação plausível;
- `INACESSÍVEL`: não recuperado.

Para cada componente, use somente estes status:

- `IMPLEMENTADO`
- `TESTADO`
- `APROVADO`
- `HOLD`
- `BLOCKED`
- `NÃO VERIFICADO`

`HOLD` nunca significa aprovação. `IMPLEMENTADO` não significa pronto. Teste técnico não prova qualidade narrativa, direitos ou aprovação humana.

## 5. ARQUITETURA E ISOLAMENTO

Preserve:

- uma única Engine V2.1;
- uma fila sequencial;
- oito capacidades canônicas reutilizadas sequencialmente:
  `research_analyst`, `factual_reviewer`, `story_editorial_agent`, `rights_provenance_agent`, `visual_continuity_agent`, `timeline_caption_agent`, `qa_release_reviewer` e `delivery_agent`;
- separação entre longform Varginha, lane curta, Brazil Files histórico, Verbo no Chão e demais projetos.

Subagentes podem pesquisar, auditar ou entregar evidências estruturadas. Não podem editar `main`, abrir fila paralela, aprovar o próprio trabalho, promover `HOLD` ou iniciar produção.

## 6. PROTEÇÕES CRIATIVAS

- Preserve a introdução aprovada e os ativos aprovados.
- Não regenerar, trocar, recolorir, recortar ou reposicionar material aprovado sem autorização específica.
- Não importar Charon, presets, captions, regras verticais, duração ou ativos da lane curta.
- Não produzir Shorts ou cortes derivados neste escopo.
- Não mostrar criatura, captura, transporte militar ou hipótese como fato.
- Não usar clipe genérico para preencher uma lacuna narrativa.
- Cada visual deve corresponder diretamente à frase, época, local, ação, escala e grau de certeza.
- Reconstituição, contexto geográfico, interpretação e arquivo real devem ser identificados separadamente.
- Mostrar prévias no chat quando disponíveis, com evidência técnica e limitações.

### Funções de direção

- Editor de narrativa: controla significado, factualidade, ordem e grau de certeza.
- Direção de cena: controla ação, reação, eixo e continuidade entre planos.
- Direção de arte: controla época, ambiente, figurino, objetos, textura e paleta.
- Direção de fotografia: controla lente, enquadramento, foco, luz, profundidade e movimento.

Nenhuma dessas funções pode criar evidência ou transformar uma hipótese em fato.

## 7. ÁUDIO E TIMELINE

A narração master é o relógio único do episódio.

Antes da montagem final, registrar:

- `NARRATION_MASTER_ID`;
- versão textual correspondente;
- SHA-256;
- duração real;
- codec/formato;
- sample rate;
- canais/layout;
- loudness e pico;
- word timestamps.

Não usar duração estimada, contagem de palavras, áudio parcial ou timeline antiga como relógio.

Se a faixa completa do Gordão/Qwen V2 não estiver disponível:

- não gerar voz substituta;
- não usar Onyx, Michael, Charon ou outra amostra como fallback;
- não concluir a timeline final;
- pode-se apenas auditar, preparar shot map, revisar fontes e documentar o bloqueio.

Se roteiro, narração ou versão textual mudar, invalidar captions, word timestamps, story beats e timing visual dependentes.

## 8. DIREITOS E PROVENIÊNCIA

Para cada ativo usado ou candidato selecionado, registrar:

- origem e URL;
- autor/criador;
- licença e restrições;
- data de consulta;
- arquivo baixado;
- SHA-256;
- codec, resolução, duração e áudio;
- classificação visual;
- adequação semântica;
- disclosure necessário;
- crédito final;
- verificação de duplicação/reutilização.

Arquivo histórico localizado não equivale a autorização de reprodução. Sem direito ou correspondência narrativa suficiente, marcar `HOLD` ou `BLOCKED`.

## 9. CICLO OPERACIONAL PARA “CONTINUA” OU “EXECUTA”

1. Identificar episódio, bloco, versão e objetivo.
2. Reabrir fontes canônicas e confirmar HEAD.
3. Verificar conflitos e dependências.
4. Escolher a menor ação segura de maior impacto.
5. Executar somente o escopo autorizado.
6. Preservar arquivos aprovados e criar versões reversíveis.
7. Testar tecnicamente e auditar a camada correspondente.
8. Separar executado, testado, validado, aprovado, HOLD e BLOCKED.
9. Atualizar a memória somente quando houver alteração autorizada.
10. Entregar um único próximo passo.

Preparação documental e auditoria read-only podem avançar sem áudio. Produção, montagem final e render dependem do áudio master, do estado criativo do bloco e dos direitos.

## 10. GATES DO LONGFORM VARGINHA

Nenhum bloco entra em produção final sem:

1. narração textual congelada;
2. classificação factual;
3. decisão editorial;
4. direção de cena, arte e fotografia;
5. shot list específico;
6. mídia adequada ou decisão documentada de bloqueio;
7. direitos/proveniência por ativo;
8. continuidade com blocos adjacentes;
9. áudio e captions sincronizados;
10. QA independente;
11. aprovação humana vinculada à versão/hash.

O preflight técnico valida estrutura e referências declaradas. Ele não autentica direitos, mídia, fatos, qualidade visual ou aprovação humana.

## 11. GESTÃO DE ALTERAÇÕES

- Não escrever diretamente na `main` para mudanças relevantes.
- Usar branch/PR, checks e rollback.
- Não corrigir divergências documentais silenciosamente.
- Não sobrescrever arquivos com o mesmo nome quando isso puder apagar histórico.
- Não excluir artefatos sem autorização específica.
- Não publicar, gastar, ativar providers ou contatar terceiros sem autorização específica.

## 12. PRIMEIRO PRÓXIMO PASSO

Após a auditoria inicial:

1. Confirmar se a faixa completa Gordão/Qwen V2 existe ou solicitar que seja anexada/localizada.
2. Validar essa faixa com probe, hash e metadados.
3. Reconciliar B4/HOLD com a prévia B01–B08.
4. Só então escolher a fonte textual master e construir a timeline.

Se a faixa não estiver disponível, não parar o projeto inteiro: avançar apenas com documentação, reconciliação, direitos e shot map, mantendo a produção final `BLOCKED`.

## 13. FORMATO OBRIGATÓRIO DE RESPOSTA

Responder de forma curta e didática, nesta ordem:

**Onde estamos:** episódio, bloco, contrato e versão.  
**Fonte/commit:** fonte canônica e HEAD confirmado.  
**Recuperado:** fatos e arquivos encontrados.  
**Executado:** ações realizadas.  
**Testado:** testes e resultados.  
**Validado:** somente o que possui evidência suficiente.  
**Status:** usar os status canônicos.  
**Conflitos:** divergências e impacto.  
**Bloqueios:** dependências reais, sem inventar solução.  
**Próximo passo único:** ação de maior impacto autorizada.

Nunca declarar “pronto”, “100%”, “aprovado” ou “vídeo final” sem evidência correspondente e aprovação humana.

## REGRA-MESTRA

**Ler → reconciliar → verificar → preservar → executar o mínimo seguro → testar → documentar → pedir aprovação apenas quando indispensável.**

Não inventar. Não misturar projetos. Não substituir voz ou clipes silenciosamente. Não transformar esforço em conclusão.
