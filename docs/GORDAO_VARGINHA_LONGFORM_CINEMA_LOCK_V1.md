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
- O agente revisor canônico (`qa_release_reviewer`) mantém a aprovação final do candidato. O usuário mantém autoridade de escopo, interrupção e solicitação de mudanças, mas não é o gate de aprovação.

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

## Emenda de reinício do candidato (2026-12-04)

A decisão explícita mais recente do usuário supersede, **somente para o novo candidato de reinício**, a meta histórica não verificada de 15–17 minutos. O novo alvo editorial é **8–10 minutos**, com duração de trabalho de aproximadamente **9 minutos (540 s)**.

Esta emenda não cria uma Engine, fila ou workflow paralelo. A orquestração continua na Engine V2.1, com os mesmos oito papéis canônicos, execução serial e gates fail-closed; a decisão final pertence ao agente revisor canônico.

### Perfil de voz da reinicialização

- referência vocal aprovada: **Qwen V2**;
- estado: **APROVADO somente como referência criativa curta**;
- evidência recuperada: referência de aproximadamente 14 segundos, preservada fora da produção;
- provider, modelo, voice ID formal, parâmetros, roteiro associado e áudio master: **HOLD / NÃO VERIFICADOS**;
- a referência curta não pode ser concatenada, esticada, repetida ou tratada como narração master;
- os samples nomeados Onyx são históricos e permanecem preservados para auditoria, mas não são selecionados para o novo candidato;
- fallback de voz: proibido;
- TTS, render, dispatch e publicação: permanecem bloqueados até um receipt de narração master verificável.

A disponibilidade de um nome de voz em qualquer provedor não prova a identidade da referência recuperada e não autoriza uma chamada de produção. O modelo/provedor efetivo deverá ser registrado antes do TTS.

### Isolamento e preservação

- O perfil histórico Qwen V2 continua preservado como baseline documental; não é uma segunda Engine.
- A lane curta, sua política Charon e seus ativos não são importados para o novo longform.
- O novo candidato começa do zero; introdução, clipes, áudio e montagem históricos não são apagados nem reutilizados automaticamente.
- Nenhuma imagem, voz ou montagem é promovida a APROVADO por esta emenda.

### Ponto atual do piloto

**Candidato de 8–10 min, situação em 08/12/2026:** a abertura V8 até 00:29,25 e o B1 de 00:29,25 a 01:29,25 são referências editoriais aceitas, não aprovações de release. O corte B2 `CONTINUIDADE_V8` foi rejeitado e não pode seguir para montagem final. Alterações de acabamento, se necessárias, ocorrem em cópia versionada, preservando as referências e sem substituir automaticamente a introdução.

O próximo trabalho é a emenda B1→B2. Quadro estático de reconstituição é estudo de arte, não evidência, tomada animada ou versão aprovada. O WAV candidato Qwen V2 tem 539,980 s, mas permanece em **HOLD** para escuta perceptiva pelo revisor. Nenhum avanço nesta seção muda o gate de produção, render ou publicação. Ver o checklist de continuidade ao fim deste contrato.

**Histórico, não aplicar ao candidato de reinício:** versões anteriores registravam B1–B2 aceitos, B3 centrado na reação e prévia B4 **Direto aos relatos**. A antiga meta de 15–17 min não foi verificada. “Narração sem novo texto” não significa retirar a voz de cortes preservados.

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
10. Gate e Entrega: validar o pacote e preparar uma decisão de versão. A aprovação criativa e final é exclusiva do agente revisor canônico, vinculada ao hash do candidato. O usuário não é o gate de aprovação. O gate também exige cobertura factual, visual, direitos, áudio, legendas, continuidade e técnica.
11. Só após decisão `APROVADO` do agente revisor, vinculada à versão/hash: congelar o pacote, registrar a decisão, preservar rollback e impedir troca automática.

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
- A pré-validação deve exigir `voice_evidence.artifact_class=NARRATION_MASTER`, perfil `Qwen V2`, hashes do roteiro e do áudio, parâmetros técnicos e duração entre 8 e 10 minutos; amostras curtas e perfis Onyx não passam.
- Não usar fallback silencioso de voz, música ou efeito.
- A narração, a trilha, os efeitos e as legendas não podem converter hipótese em fato.
- Toda alteração temporal deve respeitar a clareza da narração, a continuidade visual e o ritmo investigativo.
- As legendas devem ser sincronizadas e legíveis conforme o contrato longform aprovado; não presumir automaticamente o formato karaoke da lane curta.
- Logo, encerramento e safe zones só podem ser aplicados conforme as versões longform aprovadas.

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

A entrega do vídeo não é aprovação final. Renderização, teste técnico, revisão editorial e decisão do agente revisor são estados distintos.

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

O módulo só lê o registro. Com evidências estruturadas completas, retorna TESTADO e o hash do candidato para decisão do agente revisor. Só retorna APROVADO quando recebe uma decisão `qa_release_reviewer` vinculada ao hash, cobrindo todos os estágios e revisões. Se faltar suporte, bloqueia ou mantém HOLD; não emite APROVADO. Nenhuma autorização de render ou publicação é emitida. Alterar introdução/ativos aprovados ou estrutura de produção, gastar, publicar, excluir ou fechar o vídeo exige decisão específica.

## 15. Regra final

O longform Varginha será conduzido por blocos na Engine V2.1, com o fluxo criativo Qwen V2 como baseline de orquestração, com editor controlando o significado e diretor de arte controlando a representação. A emenda de reinício acima registra o novo candidato de 8–10 minutos e a referência Qwen V2 sem promovê-la a narração master. O Gordão coordena; o agente revisor aprova. O usuário mantém autoridade de escopo e interrupção.

Preservar materiais históricos. Não misturar a lane curta. Não inventar evidência. Não usar material inadequado para preencher lacuna. Trabalhar uma camada por vez, registrar a proveniência e bloquear o que não puder ser demonstrado.

---

## Adendo operacional: continuidade e qualidade de pré-produção

Este procedimento complementa o Cinema Lock. Não é segundo motor, não altera o Runflow e não libera TTS, render nem publicação. A linha vigente é exclusivamente longform, em inglês americano, com alvo de 8–10 minutos.

## 1. Como ler o relatório do motor

`canonical_state_audit_v1` mede consistência do repositório. Um resultado `PASS` é compatível com `longform_production.status=BLOCKED_FOR_PRODUCTION`. `--fail-on-blocked` sinaliza inconsistência de política; não comprova narração master ou validação editorial. A faixa histórica Charon/vertical não é a faixa do piloto.

## 2. Estado e próximo gate

- V8/B1 são referências aceitas de continuidade; B2 rejeitado. Preservar originais byte a byte. Comparar revisões lado a lado e manter rollback.
- WAV Qwen V2 candidato: 539,980 s. O probe de -55 dB por 0,35 s encontrou 51 intervalos. São marcas de escuta, não falhas confirmadas. A aprovação exige escuta perceptiva e decisão do revisor canônico sobre o mesmo áudio, com identidade vinculada por hash. Não transcrever, medir ou alterar a voz como substituto da escuta.
- A prova após o gate é restrita aos últimos 5 s do B1 e primeiros 20 s do B2. Só depois de revisar em movimento e com som expandir o minuto. Não reutilizar o B2 rejeitado como corte ativo.

## 3. Da intenção ao quadro

| Camada | Critério antes de avançar |
| --- | --- |
| Narrativa | Definir o que o plano faz a audiência entender e distinguir relato, alegação e evidência. Sem criatura revelada ou reconstrução apresentada como fato. |
| Arte | Verdes vivos controlados, reboco neutro, madeira terrosa, sombras legíveis, pele natural. Especificar época, materiais e desgaste de uso. Comparar luz, escala, eixo e referências antes de gerar outro plano. |
| Movimento | Para a emenda, usar muro/batente em primeiro plano, pessoa no médio e vegetação no fundo. Cortar em um movimento motivado ou no olhar. Usar parallax só quando existe separação real de profundidade e há fundo limpo suficiente. Não confundir 60 FPS com ação ou fluidez. |
| Recorte | Inspecionar cabelo, ombro, contatos, oclusões e borda revelada a 100%. Não aceitar halo, contorno tremendo, fundo esticado ou ação artificial. |
| Som | Ambiente coerente atravessa a emenda. Conservar a voz e trilha no estado aceito; mudanças precisam de escuta comparativa. Sem quedas involuntárias, cortes secos ou música sobre a fala. |
| Direitos | Classificar arquivo real, contexto geográfico, reconstituição ou visual interpretativo. Registrar autor/origem, licença, SHA-256, crédito, alterações e disclosure em inglês. Gerado é ilustração, sem VHS ou data de arquivo fictícia. |
| Gate visual | Ver a sequência na velocidade normal, depois quadro a quadro nos cortes. Checar pretos, congelamentos e duplicações, legibilidade em tela pequena e sincronismo. Um teste técnico verde não vale como aprovação criativa. |

Quando a edição estiver validada, testar título e capa fiéis à pergunta do vídeo e medir retenção na abertura após eventual publicação autorizada. Não prever visualizações a partir de efeitos ou testes técnicos.
