# GORDAO — VARGINHA LONGFORM
## CINEMA LOCK V2.1 — ORQUESTRAÇÃO DE DOCUMENTÁRIO LONGO

**Status:** contrato de direção e pré-validação somente leitura; execução de produção não integrada nem autorizada.  
**Escopo exclusivo:** documentário longo piloto **Varginha 0001**, em inglês americano, produzido no fluxo **Qwen V2**.  
A **Engine V2.1** é a arquitetura única de orquestração. **Qwen V2** é o fluxo criativo aprovado para este piloto, não uma segunda Engine. A linha do canal é exclusivamente documentário longo: sem Shorts, vídeos curtos ou cortes derivados. O ID técnico longo `varginha-0001` não é `episode-001` do Brazil Files (Noite Oficial dos OVNIs). Não importar duração, presets ou ativos do fluxo histórico.

## 1. Regra-mestra

O documentário será desenvolvido por blocos, com continuidade factual, visual e sonora.

- O **editor de narrativa longform** controla o significado: o que a cena comunica, sua função, ordem, factualidade, grau de certeza e relação com a investigação.
- **Direção de cena** controla ação, reação e continuidade entre planos; **arte** controla época, ambiente, figurino e paleta; **fotografia** controla lente, câmera, luz e composição. As três funções compartilham a capacidade Visual sem mudar o sentido aprovado.
- O **Gordão** coordena o fluxo sequencial e registra decisões, dependências, bloqueios e evidências.
- O usuário mantém a aprovação final.

A direção longa reutiliza os oito papéis canônicos. Subagentes, quando necessários, entregam evidências estruturadas ao responsável, sem editar a main, aprovar o próprio trabalho, abrir uma nova fila ou iniciar produção.

## 2. Material já aprovado e imutável

A introdução existente deve ser preservada exatamente como aprovada:

- vinheta inicial de 7,5 segundos;
- bloco de localização de 12,5 segundos;
- narração sem novo texto;
- progressão Brasil → Minas Gerais → Varginha;
- mapa autoral baseado na grade do IBGE, sem parcela, coordenada, endereço ou local exato inventado;
- panorama real de Varginha de 2015 separado em camadas de gramado e cidade, com velocidades distintas;
- créditos de Felipe Trombini, 2015, e Gabriel Moura, 2022, conforme as licenças CC BY 3.0 e CC BY 4.0 registradas;
- o panorama é contexto visual e não representa o local exato do relato.

Não reescrever, regenerar, recortar, substituir, recolorir ou alterar a introdução sem autorização específica. Qualquer conflito com ela gera HOLD.

### Ponto atual do piloto

B1–B2 aprovados; B3 mantém o foco na reação das testemunhas, sem mostrar a figura. O Teste A de 14 s foi aprovado como referência, sem substituir automaticamente a introdução. A troca B3→B4 aos 31,5 s foi rejeitada como corte seco; a transição lateral V4, prévia isolada, segue em **HOLD** para avaliação criativa. A meta de 15–17 min não é duração verificada. A indicação “narração sem novo texto” protege a versão existente; não significa retirar a voz dos cortes aprovados.

## 3. Hierarquia de decisão

Em caso de conflito, aplicar esta ordem:

1. decisão mais recente e explícita do usuário;
2. este contrato longform;
3. estado vigente, créditos e versões aprovadas;
4. fatos primários e evidências verificáveis;
5. decisão editorial;
6. decisão de direção de arte;
7. testes técnicos e QA.

A hierarquia não autoriza nenhuma função a inventar evidência. Se a decisão do usuário conflitar com um fato comprovado ou com direitos, registrar o conflito e marcar HOLD até resolução.

## 4. Funções obrigatórias do fluxo

### 4.1 Editor de narrativa longform

Responsável pela arquitetura narrativa completa em inglês americano:

- ler a narração e o estado factual antes de propor imagens;
- separar fato documentado, testemunho, alegação, hipótese, contradição e lacuna;
- definir a função de cada bloco: gancho, contexto, escalada, investigação, revelação e conclusão;
- definir o que cada cena precisa comunicar e qual informação não pode ser sugerida;
- ordenar cenas, controlar ritmo, transições e continuidade de sentido;
- exigir visual específico quando a narração exige prova, lugar, época, documento ou ação;
- bloquear cena sem suporte factual, sem fonte adequada ou com risco de induzir o público ao erro.

O editor não pode inventar documentos, testemunhos, diálogos, datas, locais, criaturas, conclusões ou causalidade. Também não pode transformar hipótese em fato por montagem, narração, trilha ou legenda.

### 4.2 Direção visual em sequência

1. **Cena:** ação, reação, entrada e saída, continuidade espacial e progressão em relação à narração.
2. **Arte:** ambiente, época, figurino, objetos, textura e cor; distinguir arquivo, contexto e reconstituição.
3. **Fotografia:** enquadramento, lente, profundidade, foco, movimento, luz, contraste e atmosfera.

As três funções devem representar exatamente a intenção editorial. Não dramatizar como fato, esconder limites por montagem ou trocar a introdução para obter impacto.

## 5. Ordem operacional do mesmo motor

0. Inicializar um bloco: run, episódio, bloco, versão, main de referência, branch, insumos e riscos.
1. Congelar narração exata, roteiro, objetivo, introdução, ativos aprovados, créditos e restrições.
2. Pesquisa e Fatos: registrar fonte primária e classificar fatos, testemunhos, alegações, hipóteses, contradições e lacunas. Se não houver suporte, HOLD.
3. Narrativa: decidir pergunta, emoção, grau de certeza, revelação, imagem necessária e exclusões.
4. Visual / Cena: definir ação, reação, planos, eixo, progressão e relação com a voz.
5. Visual / Arte e Fotografia: tratar época, mundo, cor, composição, óptica, luz e movimento.
6. Visual / Seleção: classificar candidatos e descartar material genérico ou enganoso.
7. Direitos: conferir licença por ativo após a seleção e antes de usar, incluindo proveniência, reutilização e crédito.
8. Timeline: montar provisoriamente com voz e direção aprovadas, mídia validada, legendas em sincronia e nenhum fallback.
9. QA independente: revisar fatos, narrativa, cena, arte/fotografia, direitos, continuidade, áudio, legendas, duplicação e técnica; o único revisor não pode ser o produtor.
10. Gate e Entrega: validar o pacote e preparar uma decisão de versão. A aprovação criativa e final é exclusivamente do usuário.
11. Só após aprovação explícita vinculada à versão/hash: congelar o pacote, registrar a decisão, preservar rollback e impedir troca automática.

A ordem acima é de checkpoints do **documentário**, não uma alteração na ordem de dispatch do Copiloto histórico. Em particular, Direitos valida os materiais escolhidos pelo Visual. A pré-validação reaproveita os oito identificadores canônicos sem chamar executores, providers, TTS, rede, fila, render ou publicação. Um recibo ou relatório de teste não libera o vídeo.

## 6. Classificação visual obrigatória

Todo recurso visual deve receber uma classificação antes de entrar na timeline:

- **ARQUIVO REAL:** material histórico ou documental comprovado;
- **RECONSTITUIÇÃO DRAMATIZADA:** cena criada para representar uma hipótese, testemunho ou acontecimento sem filmagem original;
- **CONTEXTO GEOGRÁFICO:** imagem de local, paisagem, cidade ou mapa usada para orientar o público;
- **VISUAL INTERPRETATIVO:** imagem atmosférica ou conceitual usada para traduzir estado, tensão ou possibilidade.

Material de banco, geração ou reconstituição nunca pode ser apresentado como filmagem de 1996. Quando necessário, usar disclosure claro como **DRAMATIZED REENACTMENT**. A classificação e a origem devem acompanhar o ativo até a entrega.

## 7. Direção cinematográfica

A linguagem visual do longform deve ser:

- documental, sombria, densa e sóbria;
- fotorealista quando a cena for concreta;
- iluminada por luz natural ou motivada pela fonte diegética;
- com textura de arquivo apenas quando houver justificativa;
- com vermelho como acento narrativo controlado;
- com câmera, zoom e transições discretos, sempre subordinados ao sentido;
- com continuidade física entre planos: direção do olhar, posição, luz, escala, clima e estado dos objetos.

Proibidos sem justificativa editorial e aprovação:

- HUD, interfaces, gráficos ou texto inventado;
- mapas decorativos ou sem função clara;
- relógios e objetos inseridos apenas para preencher tela;
- criatura mostrada antes de haver base narrativa para isso;
- explicação visual prematura de um fenômeno ainda investigado;
- anacronismos, locais incorretos, figurinos incompatíveis;
- stock genérico que não corresponde à narração;
- filtros pesados, glitches gratuitos, estética de videogame ou fantasia;
- reutilização de clipe entre episódios sem autorização;
- qualquer imagem que faça hipótese parecer evidência.

O mapa já aprovado na introdução é exceção controlada e deve permanecer com a função de localização estabelecida.

### Composição e montagem de prévia

O [adaptador de composição manual](../integrations/cinema_preview/README.md) pode preparar planos 2.5D para a timeline de revisão. O adaptador não é autorização de uso de mídia, não inicia produção e não substitui a revisão de narrativa, direitos e continuidade. Usá-lo apenas quando a profundidade ou o movimento tiver função no plano.

## 8. Protocolo por bloco

Nenhum bloco avança sem os campos abaixo:

1. objetivo narrativo;
2. texto exato da narração;
3. classificação factual;
4. decisão editorial: o que o público deve entender;
5. direção de arte: como isso será representado;
6. shot list com plano, ação, escala, movimento e duração proposta;
7. fonte, licença, proveniência e disclosure;
8. exclusões: o que não mostrar e por quê;
9. plano de continuidade com blocos adjacentes;
10. montagem, áudio e legendas previstos;
11. revisão factual, editorial, visual e de direitos;
12. status.

Para o bloco corrente, a produção permanece bloqueada até que a avaliação determine que há evidência e material adequados. Não preencher lacunas com imagens genéricas.

## 9. Direitos e proveniência

Para cada ativo, registrar:

- origem e URL;
- autor, data e licença;
- SHA-256 quando houver arquivo baixado;
- formato, resolução, duração e características técnicas;
- classificação visual;
- adequação à narração;
- disclosure exigido;
- presença ou ausência de duplicação;
- crédito final necessário.

Preservar clipes, áudio, logo, créditos, montagem e versões aprovadas. Não substituir um ativo aprovado para resolver um problema de outra camada. HOLD não significa aprovação.

## 10. Áudio, timeline e legendas

Aplicar somente o contrato audiovisual do longform Varginha/Qwen V2.

- Não importar voz, duração, mixagem, legendas, presets ou regras da lane curta.
- Não usar fallback silencioso de voz, música ou efeito.
- A narração, a trilha, os efeitos e as legendas não podem converter hipótese em fato.
- Toda alteração temporal deve respeitar a clareza da narração, a continuidade visual e o ritmo investigativo.
- As legendas devem ser sincronizadas e legíveis conforme o contrato longform aprovado; não presumir automaticamente o formato karaoke da lane curta.
- Logo, encerramento e safe zones só podem ser aplicados conforme as versões longform aprovadas.

### Trava de montagem corrida e antecipação de falhas

- Antes de renderizar o bloco, decidir **para que serve cada emenda**. Marcar na timeline imagem, voz, ambiente e texto que entram e saem. Um corte seco pode ser a escolha certa se for intencional; não entregar um corte seco no lugar da transição planejada.
- Revisar a sequência montada no FPS de entrega. Render mais alto pode ajudar a construir uma animação, mas exportar a 60 fps ou duplicar quadros não comprova fluidez. Conferir movimento, congelamentos, saltos, foco e sobreposição em velocidade normal, e inspecionar quadros onde houver dúvida.
- Para cada emenda do trecho, verificar contexto antes e depois, legibilidade, voz/ambiente no corte, licenças e identificação de arquivo ou reconstituição. Se houver tranco ou efeito ausente, ponto sem função narrativa, áudio deslocado, legenda ilegível ou falha de procedência: HOLD. Corrigir primeiro, não entregar a falha como se fosse apenas uma escolha do usuário.
- O teste isolado ajuda a diagnosticar; não substitui a montagem corrida. O gate requer FPS da timeline e do export iguais, hash do arquivo revisado, janela de quadros e evidências por emenda, mais QA independente ligado ao mesmo hash. Conferir novamente a montagem completa antes de pedir aprovação final. Este gate valida o registro, não assiste o filme nem promete aprovação criativa.
- Ao entregar, indique o problema que já antecipou e resolveu, o que foi preservado e a próxima decisão útil. Não empilhe testes nem avance para o B5 enquanto a troca B3→B4 estiver em avaliação.

## 11. Status permitidos

Usar somente estes status:

- IMPLEMENTADO
- TESTADO
- APROVADO
- HOLD
- BLOCKED
- NÃO VERIFICADO

Não usar “quase pronto”, “aprovado com ressalvas” ou equivalentes como substituto de HOLD/BLOCKED. “IMPLEMENTADO” não significa “APROVADO”.

## 12. Critérios de QA e liberação

Antes da aprovação final, verificar:

- a narração não contém afirmação sem classificação ou fonte;
- cada plano representa exatamente a função editorial aprovada;
- nenhum arquivo real foi confundido com reconstituição;
- nenhum visual contradiz época, local, ação ou escala;
- não há duplicação indevida de clipes;
- direitos, créditos, URL e hashes estão registrados;
- áudio e legendas estão sincronizados e sem fallback silencioso;
- a introdução está intacta;
- não houve mistura de regras da lane curta;
- a timeline mantém continuidade e não sugere conclusão antes da hora;
- todos os bloqueios estão resolvidos ou explicitamente mantidos.

A entrega do vídeo não é aprovação final. Renderização, teste técnico, revisão editorial e aprovação do usuário são estados distintos.

## 13. Formato obrigatório de resposta do Gordão

Toda atualização deve informar, nesta ordem:

**Onde estamos:** Varginha 0001, bloco atual, versão do contrato e estado.  
**Decisão do editor:** função narrativa, significado e limites factuais.  
**Cena / Arte / Fotografia:** ação e progressão, ambiente e estética, câmera e luz.  
**Direitos:** fontes, licenças, créditos e pendências.  
**Preservado:** introdução, ativos, créditos e decisões aprovadas.  
**Executado:** ações realizadas e arquivos/IDs afetados.  
**Validado:** testes e evidências verificáveis.  
**Bloqueado:** pendências, riscos e motivo do HOLD/BLOCKED.  
**Próximo passo único:** a ação de maior impacto que estiver autorizada.

## 14. Uso da pré-validação

Execute a partir da raiz do checkout:

```sh
python -m production.varginha_longform_preflight_v21 registro.json \
  --main-sha <sha-verificado-da-main> --intro-sha256 <hash-da-intro-aprovada>
python -m unittest discover -s tests -p 'test_varginha_longform_preflight_v21.py'
```

Forneça a revisão e o hash a partir das fontes confirmadas, independentemente do registro submetido. O registro JSON contém run, episódio, bloco, branch, versão, idioma/fluxo/formato, insumos congelados e bloqueios; os recibos em sequência ligam a cada etapa seu papel, produtor, evidência e o hash da etapa anterior. O protocolo narrativo deste documento continua obrigatório: a pré-validação checa estrutura e referências declaradas, não autentica direitos, revisores, arquivos, material de origem ou decisões humanas. Use os testes como exemplo de estrutura, nunca como evidência do episódio.

O módulo só lê o registro. Com evidências estruturadas completas, retorna TESTADO e o hash do candidato para revisão humana. Se faltar suporte, bloqueia ou mantém HOLD; não emite APROVADO. Nenhuma autorização de render ou publicação é emitida. Alterar introdução/ativos aprovados ou estrutura de produção, gastar, publicar, excluir ou fechar o vídeo exige decisão específica.

## 15. Regra final

O longform Varginha será conduzido por blocos, na Engine V2.1, com o fluxo criativo Qwen V2, com editor controlando o significado e diretor de arte controlando a representação. O Gordão coordena; o usuário aprova.

Preservar a introdução. Não misturar a lane curta. Não inventar evidência. Não usar material inadequado para preencher lacuna. Trabalhar uma camada por vez, registrar a proveniência e bloquear o que não puder ser demonstrado.
