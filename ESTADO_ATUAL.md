# ESTADO_ATUAL.md — BECAUSE OF THIS

**Data da verificação:** 2026-12-04  
**Repositório canônico:** `BORELLITO/because-of-this-engine`  
**Branch canônica:** `main`  
**HEAD live:** `refs/heads/main` é a fonte de verdade; o SHA deve ser confirmado via API imediatamente antes de cada alteração.  
**Último SHA lido antes desta reconciliação:** `436908835cdb79e802cb0650fbfe10260fe87e08` (registro operacional, não autorreferente).  
**Commit verificado:** `refs/heads/main` — confirmar o SHA via API imediatamente antes de cada alteração; este campo evita um SHA estático autorreferente.  
**Commit técnico de referência anterior:** `875b6b2a5fa614054d9280d5fc98f97f2ab42a20` (marcador documental anterior; superseded pelo HEAD live)  
**Lock longform:** `docs/GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md`, blob `069dcea3ff1d6bb576889c039e138a4a3895b984`  
**Transparência:** mudanças relevantes exigem relatório completo no PR.

## Direção editorial vigente (03/12/2026)

Somente documentários longos em inglês americano; nenhum Short ou corte derivado. O [contrato do piloto Varginha 0001](docs/GORDAO_VARGINHA_LONGFORM_CINEMA_LOCK_V1.md) é a referência operacional longa: Engine V2.1, fluxo criativo Qwen V2, intro preservada, B4 em HOLD para avaliação. A seção técnica abaixo documenta a arquitetura e o fluxo histórico protegido, não uma autorização para usar Charon, karaoke ou o Runflow curto em Varginha.

## Regra editorial de alcance universal

O [Master V5.1](docs/PROMPT_MASTER_DOCUMENTARY_V51.md#contrato-universal-do-canal-v1)
preserva as referências e define as checagens do **canal inteiro**, inclusive
aberturas reaproveitadas, dissoluções e créditos. O módulo
`production/documentary_plan_v51.py` valida o registro de cobertura antes da
revisão formal do piloto. O padrão pode ser verificado sem escolher um caso;
a produção de outro episódio continua dependente do seu próprio perfil e
do fluxo canônico. Nada nesta regra habilita TTS, render, Drive ou publicação.

## Estado canônico

O projeto possui um único motor canônico V2.1 e uma única fila operacional.
O Copiloto supervisiona análise, QA, handoff e entrega; não é um segundo
renderizador.

- Produção automática: **DESATIVADA**.
- TTS, render, Drive e publicação: **NÃO EXECUTADOS** nesta atualização.
- Execução paralela: **PROIBIDA**.
- Fallback silencioso: **PROIBIDO**.
- Karaoke, safe zone, direitos, continuidade visual e identidade do canal:
  **preservados**.
- O dispatch real do Runflow permanece manual ou em workflow separado,
  exigindo autorização específica.

## Arquitetura vigente

### Copiloto Canônico

Oito papéis sequenciais:

1. `research_analyst`
2. `factual_reviewer`
3. `story_editorial_agent`
4. `rights_provenance_agent`
5. `visual_continuity_agent`
6. `timeline_caption_agent`
7. `qa_release_reviewer`
8. `delivery_agent`

### Brazil Files

Os 11 blocos editoriais e 22 checkpoints de analista/revisor permanecem
preservados. O crosswalk executável reutiliza as oito capacidades canônicas,
sem criar agentes, motores ou filas paralelas.

- Módulo: `production/brazil_files_canonical_crosswalk_v1.py`
- Checkpoints: **22**
- Capacidades: **8**
- Modo: `SEQUENTIAL_REUSE_CANONICAL_AGENT`
- Handoff terminal: `delivery_agent`, somente após 22 recibos `PASS`

### Handoff para Runflow

O módulo `production/copilot_runflow_handoff_v1.py` é somente leitura. Ele
retorna `READY_FOR_RUNFLOW_PREPARATION_GATE` apenas quando:

- a fila está em `ENGINE_QUEUE`, sem execução ativa;
- os oito recibos canônicos estão em `PASS` e na ordem correta;
- o crosswalk Brazil Files está aprovado;
- a revisão da memória e o hash da política estão atuais.

Qualquer divergência retorna `RUNFLOW_HANDOFF_BLOCKED`.

### Gate de preparação integrado ao Runflow

O único workflow operacional, `.github/workflows/because-of-this-runflow.yml`, agora
executa `production/runflow_preparation_gate_v21.py` antes da auditoria canônica,
intake visual e render. O gate valida:

- `production/skills_registry_v21.py`, com oito skills 1:1 aos agentes canônicos;
- crosswalk Brazil Files 22→8 e receipts de analista/revisor;
- oito receipts canônicos, fila e contexto de memória/política;
- dossier visual, proveniência, direitos e não reutilização;
- namespace `episodes/brazil-files/<episode-id>` sem misturar projetos.

A compatibilidade histórica está limitada ao pacote registrado `episode-005`.
Pacotes Brazil Files novos sem evidências reais permanecem bloqueados. O gate é
read-only, serial, sem rede, sem custo, sem TTS, sem Drive e sem publicação.

## Evidências verificadas

- PR #211 — lane canônica de oito papéis integrada.
- PR #212 — crosswalk Brazil Files 22→8 integrado.
- PR #213 — handoff read-only Copiloto→Runflow integrado.
- PR #215 — preflight real do Brazil Files EP001 integrado, mantendo o caso bloqueado.
- PR #217 — dossiê narrativo sourced de 16 beats integrado ao preflight e ao gate técnico; clip research permanece pendente.
- PR #219 — registro fail-closed de fontes gratuitas de clipes integrado ao gate; licenças continuam verificadas por asset.
- PR #221 — semente de pesquisa com candidatos reais por beat, todos em HOLD, integrada ao gate sem liberar seleção.
- PR #223 — lock de isolamento de namespace integrado; o pacote legado permanece preservado e não é sobrescrito.
- PR #225 — primeiro recibo real de clipe (B03-C02) integrado com licença declarada, download, fingerprint SHA-256 e probe técnico; produção continua bloqueada.
- PR #227 — segundo recibo real de clipe (B02-C01, mapa do Brasil em 4K) integrado com licença declarada, download, fingerprint SHA-256 e probe técnico.
- PR #229 — trava fail-closed de inventário dos recibos de clipe integrada ao preflight; conta apenas JSONs válidos, rejeita duplicatas e não libera produção.
- PR #231 — contagem endurecida: recibos com erro local ou duplicatas não contribuem para os 22 válidos.
- PR #233 — B04-C01 rejeitado por mostrar rosto; B04-C02 integrado com mãos ajustando rádio, licença, fingerprint e probe técnico verificados.
- PR #235 — B05-C03 integrado como recibo HOLD: aeronave noturna em 16:9, licença, fingerprint e probe técnico verificados; seleção e produção continuam bloqueadas.
- PR #237 — B06-C03 integrado como recibo HOLD: cockpit faceless em 16:9, licença Pixabay, fingerprint e probe técnico verificados; seleção e produção continuam bloqueadas.
- PR #239 — B07-C01 integrado como recibo HOLD: mãos sem rosto organizando documentos de investigação em 16:9, licença Pexels, fingerprint e probe técnico verificados; seleção e produção continuam bloqueadas.
- PR #241 — B08-C02 integrado como recibo HOLD: pastas de documentos em close-up 16:9, licença Pixabay, fingerprint e probe técnico verificados; seleção e produção continuam bloqueadas.
- PR #243 — B09-C01 integrado como recibo HOLD: waveform de áudio em 16:9, licença Pixabay, fingerprint e probe técnico verificados; seleção e produção continuam bloqueadas.
- PR #245 — B10-C01 integrado como recibo HOLD: mãos sem rosto organizando arquivos em prateleira 16:9, licença Pexels, fingerprint e probe técnico verificados; seleção e produção continuam bloqueadas.
- PR #247 — B11-C01 integrado como recibo HOLD: céu noturno natural com estrelas e silhueta montanhosa em 16:9, licença Pixabay, fingerprint e probe técnico verificados; seleção e produção continuam bloqueadas.
- PR #250 — B12-C01 rejeitado por reutilização do asset B07-C01; B12-C02 adicionado em HOLD como reenactment documental distinto, sem promover o candidato nem liberar produção; reprodução do relatório SIAN permanece condicionada a direitos específicos.
- PR #252 — B12-C02 integrado como recibo HOLD: páginas com caracteres impressos em reenactment documental Pexels, fingerprint e probe H.264 verificados; não é o relatório SIAN original e seleção/produção continuam bloqueadas.
- PR #254 — B13-C01 integrado como recibo HOLD: pôr do sol, horizonte e silhueta natural do Pixabay, SHA-256/probe/fingerprint visual verificados; divergência de duração entre player e arquivo baixado registrada; seleção e produção continuam bloqueadas.
- PR #258 — B14-C01 validado e rejeitado semanticamente: vídeo vertical genérico de arquivo, com pessoa identificável, sem sinal brasileiro, pasta documental ou identificador SIAN; não foi criado receipt.
- B14-C02 — candidato Pexels em HOLD: estantes e pastas em 16:9, arquivo baixado e fingerprint verificados; ainda falta cue brasileiro e identificador SIAN documental claramente autorizado.
- PR #259 — B14-C02 registrado em HOLD após download, fingerprint, probe e revisão visual; não é receipt e não libera seleção ou produção.
- PR #260 — memória reconciliada após a pesquisa B14; produção e Runflow continuam bloqueados.
- B14-C03 — fonte oficial do Arquivo Nacional localizada para o relatório de 19/05/1986 (`BR_DFANBSB_ARX_256_p0005_0005`); permanece em HOLD porque o uso visual exige reconciliação de licença/Termo de Utilização.
- PR #262 — candidato oficial B14-C03 registrado em HOLD; nenhum arquivo foi reproduzido e nenhum direito foi presumido.
- B14-C04 — receipt Pixabay integrado em HOLD: close-up 4K de pastas/arquivos em 16:9, SHA-256/probe/fingerprint verificados; é reenactment genérico e não o documento SIAN primário.
- B15-C01 — receipt Pixabay integrado em HOLD: panorama aéreo noturno explicitamente identificado como São Paulo, Brasil, em 4K/16:9, SHA-256/probe/fingerprint verificados; é contexto geográfico, não evidência do evento de 1986.
- B15-C02 — receipt Pexels integrado em HOLD: panorama aéreo 4K/16:9 de cidade brasileira ao entardecer, SHA-256/probe/fingerprint verificados; é contexto geográfico sem marco visual inequívoco, não evidência do evento de 1986.
- B16-C01 — bloqueado para receipt: o gerador canônico do outro existe, mas o background aprovado necessário não está presente na branch `main`; o wordmark horizontal isolado não comprova o card final preto empilhado de 5,5 s.
- PR #264 — B14-C04 mesclado após CI, gate técnico, integração canônica, superfície ativa e núcleo imutável aprovados.
- PR #266 — B15-C01 mesclado após transparência formal, CI, gate técnico, integração canônica, superfície ativa e núcleo imutável aprovados; receipt permanece em HOLD.
- PR #268 — B01-C01 mesclado após CI, gate técnico, integração canônica, superfície ativa e núcleo imutável aprovados; receipt permanece em HOLD.
- B01-C02 — receipt Pexels integrado em HOLD: decolagem noturna vertical 9:16 com luzes de pista/navegação, SHA-256/probe/fingerprint verificados; é alternativa contextual, não evidência do evento de 1986.
- B03-C01 — receipt Pexels integrado em HOLD: operador sem rosto ajustando console/radar vintage em 16:9, SHA-256/probe/fingerprint verificados; é reconstituição contextual, não prova da operação brasileira de 1986.
- PR #270 — B01-C02 mesclado após CI, gate técnico, integração canônica, superfície ativa e núcleo imutável aprovados; receipt permanece em HOLD.
- PR #272 — B03-C01 mesclado após CI, gate técnico, integração canônica, superfície ativa e núcleo imutável aprovados; receipt permanece em HOLD.
- PR #274 — B15-C02 mesclado após CI, gate técnico, integração canônica, superfície ativa e núcleo imutável aprovados; receipt permanece em HOLD.
- PR #280 — integração das skills canônicas, gate de preparação, resolução de namespace e proteção contra bypass; mesclado no commit `938f0ff3ec5e2301d9a69b9b7ccac9f10e2668dd`; checks pré-merge e pós-merge aprovados.
- PR #282 — correção dos paths do gate Brazil Files para a raiz oficial do pacote; mesclada no commit `125cf67c6c09879290492d96de3a282952c2657d`; checks pré-merge e pós-merge aprovados.
- PR #283 — reconciliação documental do ponteiro de estado com o commit vigente da PR #282; em validação neste PR.
- Gate técnico do Copiloto: **PASS**.
- Active surface: **PASS**.
- Immutable core: **PASS**.
- Integração V2.1: **PASS**.
- CI canônico pós-merge da PR #280: **PASS**.

## Auditoria da narração master — 2026-12-04

- **Drive nativo:** buscas por `Varginha Qwen V2`, `Varginha` e `Qwen` não retornaram arquivos ou pastas.
- **Library:** a busca por referências de Varginha/Qwen retornou roteiros, relatórios e prévias, mas nenhum áudio master; buscas por extensões de áudio não localizaram faixa Gordão/Qwen V2.
- **Falso positivo excluído:** `BOT_EP005_AUDIO_QA_REPORT.json` descreve somente o `episode-005`, voz Charon, experimento de áudio sem render/publicação; não é a narração de Varginha e não pode ser reutilizado.
- **Conclusão:** `NARRATION_MASTER_ID`, SHA-256, duração real, codec, sample rate, canais, loudness, pico e word timestamps da narração Varginha estão **INACESSÍVEIS**. Não gerar voz substituta nem concluir timeline/render.

## Auditoria pública do B08 — 2026-12-04

- **Fonte live:** a página do Estado de Minas foi aberta no navegador nativo e exibiu o recorte da reportagem de 2 de fevereiro de 1996, com o título sobre depoimentos de testemunhas e o crédito visual `Tony Basilio/Arquivo EM`.
- **Arquivo observado:** `https://midias.em.com.br/_midias/jpg/2025/12/18/et-varginha20-62266645.jpg`, resolução exibida `2136×1201`; o recorte mostra a página jornalística, a fotografia contextual e a legenda original.
- **Adequação:** material semanticamente pertinente como documento/arquivo contextual, não como prova independente nem como confirmação do conteúdo jornalístico.
- **Direitos:** nenhuma licença de reprodução mundial/monetizada foi encontrada na página auditada; o ativo permanece **HOLD**. Nenhum contato foi enviado e nenhum arquivo foi incorporado à timeline.
- **Preservação:** V11, B4, introdução e ativos aprovados não foram alterados; não houve render ou prévia B08 nova.

## Auditoria do candidato B08 em banco gratuito — 2026-12-04

- **Fonte:** Pexels — https://www.pexels.com/photo/a-person-in-black-blazer-holding-on-to-a-desk-with-newspaper-clipping-8382083/
- **Autor exibido:** cottonbro studio.
- **Licença consultada:** https://www.pexels.com/license/ — uso gratuito, edição permitida e atribuição não obrigatória, sujeito às restrições da licença.
- **Arquivo baixado para auditoria:** JPEG, 6720×4480, proporção 3:2, 2,034 MiB; SHA-256 `86302cbf79797221b48f9d76ac215809e83e069f6c183ea004f61a1e75814008`.
- **Revisão visual:** mostra mãos, pasta, papéis e jornal com fotografia desfocada; não mostra criatura, captura, hospital específico, testemunha identificável ou documento histórico brasileiro.
- **Classificação:** `RECONSTITUIÇÃO DRAMATIZADA` / contexto documental. Não apresentar como arquivo real de 1996, relatório SIAN ou recorte do Estado de Minas.
- **Adequação:** candidato útil para ilustrar a ideia de investigação jornalística do B08, mas ainda genérico para afirmar a matéria sobre duas testemunhas e hospitais.
- **Decisão:** `HOLD`; `selected_for_production=false`; `production_started=false`. Não foi incorporado à V11, à timeline ou a qualquer render.
- **Limite:** o arquivo baixado é evidência local desta auditoria; a promoção exigiria receipt canônico, disclosure de reconstituição, registro durável do asset e revisão independente do bloco.

## Pendências reais

Varginha 0001: o perfil longform consta no contrato do Copiloto; a CI técnica verifica sua configuração e regressões, sem despachar produção. Falta a avaliação criativa da prévia B4. As pendências numeradas abaixo registram o fluxo histórico Brazil Files; não são uma fila editorial ativa.

1. Manifestos de provedores reais continuam ausentes; o provider readiness
   permanece fail-closed e sem custo. O novo gate de preparação também bloqueia
   qualquer pacote Brazil Files sem receipts completos.
2. O Runflow ainda não é disparado automaticamente pelo Copiloto; o handoff
   validado apenas prepara a autorização. A execução operacional continua manual
   pelo workflow único, conforme a política vigente.
3. Nenhum vídeo final foi produzido por estas mudanças.
4. O preflight do EP001 reconhece o dossiê narrativo, o registro de fontes, a
   semente de pesquisa e o lock de namespace. A trava de recibos contabiliza somente
   evidências verificadas: na auditoria histórica havia 18 recibos válidos (B01-C01, B01-C02, B03-C01, B03-C02, B02-C01, B04-C02, B05-C03, B06-C03, B07-C01, B08-C02, B09-C01, B10-C01, B11-C01, B12-C02, B13-C01, B14-C04, B15-C01 e B15-C02) e faltavam 4 para
   o mínimo de 22; B04-C01 foi rejeitado na revisão semântica por expor rosto. O dossiê
   completo de seleção, os 22 checkpoints, continuidade e
   revisão final de direitos/fingerprints continuam pendentes; B12-C02 permanece como reenactment documental, B14-C01 foi rejeitado por desalinhamento semântico e qualquer frame ou identificador do relatório SIAN ainda exige clearance específico.
5. Qualquer ativação de provedor, gasto, publicação ou dispatch de produção
   exige mudança separada e autorização específica.

## Reconciliação da nova direção do usuário (2026-12-04)

A decisão mais recente do usuário solicita **refazer o piloto Varginha do zero**, como documentário longo em inglês americano, com duração entre **8 e 10 minutos** e média operacional de aproximadamente **9 minutos**. Esta decisão supersede a meta histórica não verificada de 15–17 minutos para o novo candidato, mas não autoriza apagar ou sobrescrever a introdução, clipes, áudios ou montagens antigas: eles permanecem protegidos como histórico até uma decisão de corte vinculada a hash.

O arquivo de referência recebido foi catalogado fora do repositório, sem alteração de ativos canônicos:

- arquivo: `214973.mp4`;
- duração verificada: 61,25 s;
- vídeo: 1920×1080, H.264 High, 24 fps;
- áudio: AAC LC, estéreo, 48 kHz;
- SHA-256: `d017d57af8020b919faa7331f4dfc1c9e1af473d415c5f5f86d2ec3526b8b9c4`;
- função: referência audiovisual, não master longform;
- classificação visual observada: cidade/contexto, reconstituição dramatizada e reconstrução ilustrativa, com disclosure visível.

A evidência mais recente do handoff identifica a referência vocal aprovada como **Qwen V2**, não Onyx. A referência recuperada é curta e serve apenas para direção vocal; ela não prova a existência de uma faixa master de 8–10 minutos nem fornece, sozinha, provider, modelo, voice ID formal, parâmetros e receipt completo.

Portanto:

- a referência curta Qwen V2 permanece **APROVADA somente como referência criativa**, sem promoção para produção;
- a identidade técnica completa da voz, o roteiro associado e a faixa master continuam **HOLD / NÃO VERIFICADOS**;
- os samples nomeados Onyx permanecem preservados para auditoria, mas não são selecionados para o novo candidato e não podem virar fallback silencioso;
- não produzir TTS, concatenar samples, renderizar, despachar ou publicar até existir receipt verificável da narração master;
- o novo pacote continua dentro da Engine V2.1, fila serial e lock longform;
- a referência visual pode orientar a direção, mas não promove nenhum clipe ou áudio a aprovado.

### Estado desta reconciliação

- **IMPLEMENTADO:** branch de reconciliação criada a partir do HEAD live `bb7268de...`; nova direção documentada; referência catalogada por hash.
- **TESTADO:** HEAD, lock, duração, codecs, resolução, taxa de quadros e áudio conferidos.
- **VALIDADO:** conflito entre o marcador antigo `875b6b2a...` e o HEAD live resolvido documentalmente; produção continua desativada.
- **APROVADO:** somente a referência curta Qwen V2 como referência criativa; nenhum novo master, voz de produção, clipe ou montagem.
- **HOLD:** receipt da narração master Qwen V2, identidade técnica completa e mapeamento ao roteiro.
- **BLOCKED:** produção do novo vídeo até o receipt da narração master Qwen V2 e o briefing editorial de 8–10 minutos estarem registrados.

## Próxima ação prioritária

Avaliar a prévia B4 de Varginha 0001. Não avançar para o B5 ou para produção integral sem resolver esse HOLD.

### Registro histórico do EP001 Brazil Files, sem autorização de execução

O snapshot histórico tinha quatro receipts faltantes. A verificação de 03/12 encontrou 22 comprovantes válidos no inventário, sem liberar seleção, handoff ou produção. O checklist técnico histórico não se aplica a Varginha.


## Reconciliação de voz e artifacts no GitHub — 2026-12-04

A auditoria da `main`, do inventário recursivo de arquivos e dos artifacts do GitHub Actions separou a evidência existente do piloto Varginha da evidência histórica de outros episódios.

### Fatos comprovados

- A `main` live foi confirmada em `301245fac237cfc0790ecf48f3a317787a8f5c3a`.
- O lock vigente foi confirmado no blob `5a448deba52a4587ff8a67639e1ab3c3aec00a89`.
- O artifact de narração comprovado no repositório é do `episode-005`: `episode005-gemini-charon-narration`.
- Esse artifact registra provider `gemini_tts`, voz `Charon`, modelo `gemini-3.8-flash-tts`, duração `73.84 s`, áudio SHA-256 `0746581eae60c3cccf69173f24658b8dc49fdbb85c74d060c26b7dcecae66ebe` e execução `42278191077`.
- O mesmo registro declara `final_mix_bound=false` e `release_authorized=false`.
- O artifact de captions correspondente também é do `episode-005`, não de Varginha.
- O inventário público de artifacts do GitHub Actions pesquisado não contém artifact nomeado como Varginha, Onyx ou Qwen; os artifacts de voz encontrados são Charon dos episódios 005 e 006.
- A árvore versionada da `main` não contém áudio Varginha/Onyx nem master Varginha; porém, a Library persistente contém dois samples de áudio associados a Onyx, localizados fora do GitHub.
- Os dois samples encontrados são parciais e apenas nomeados `Onyx`: uma abertura de 24,024 s e um teste de 95,448 s. Nenhum master longform de 8–10 minutos foi localizado.
- A prévia `Varginha_0001_Creditos_e_Validacao_R2.txt` registra explicitamente que somente a primeira frase foi sintetizada novamente com o perfil **Qwen aprovado**; o restante da faixa foi preservado. Essa prévia não é comprovadamente Onyx.
- A amostra `Varginha_Qwen_Direcao_V2.mp3` é a referência vocal aprovada recuperada: Library `libfile_148253939bec81919a43dce02f014981`, 14,208 s, 170.828 bytes, SHA-256 `2ec2d6b4167ca86769002483b0199eab7658944c46a9ffa85101ee475143252b`. Ela é uma referência curta, não um master longform.
- A prévia V8 possui 42,083 s e áudio AAC estéreo a 48 kHz; a extração auditada tem SHA-256 `7a0b73268ce4b5fe9d9fb1cb456a07a274323a92e9bdd1572ec4e08b6e8cce12`. A comparação limitada com os primeiros 14,208 s da amostra Qwen teve correlação máxima `0,020377`; por mixagem/processamento isso não identifica a voz, mas também não comprova que a tomada Qwen recuperada foi incorporada à V8.
- Duas referências Qwen adicionais foram auditadas: `Varginha_Abertura_Qwen_V2.mp3` (Library `libfile_ce1016295e108191ae6d501708262662`, 17,832 s, SHA-256 `64895874cade46eb002c30c2a47218566e57527fd9626a412d5bbb67fe44d19c`) e `Varginha_Qwen_Audicao_Inquerito.mp3` (Library `libfile_5bce6bb3e280819180a086e780f6ed8f`, 13,656 s, SHA-256 `e4e1878ab11b72a05687449a3ad0174a22e0b17914f90cad3edf63a193f32c9c`).
- Auditoria complementar encontrou dois arquivos históricos adicionais na Library: `Varginha_Abertura_Michael.mp3` (Library `libfile_b9a0d35523c08191a8160094550f1c4f`, 22,968 s, MP3 24 kHz mono, SHA-256 `87273d2fca2212bbaf88360cbd86c425921bf6139a5e6faae30bde3b1d99ea26`) e `Varginha_Abertura_Montagem.mp3` (Library `libfile_db509fff8c1c8191a3f37b169df3032a`, 17,184 s, MP3 24 kHz mono, SHA-256 `706ba45037f3cf41c767b37bbdfae384078a064259eff7aff38dae8c9956f569`). Ambos são samples/montagens históricas sem receipt e não são master longform; foram preservados somente para auditoria.
- As correlações máximas dessas duas referências contra a abertura da V8 foram `0,025219` e `0,013195`; por mixagem/processamento, isso não identifica voz, e nenhuma tomada foi promovida como áudio exato da V8.
- Os samples nomeados Onyx não possuem receipt de provider/voice ID nem vínculo documental com a prévia R2; o nome do arquivo não prova a identidade da voz audível.

### Evidência parcial fora do GitHub

- `Varginha_Abertura_Onyx.mp3` — Library `libfile_32c748eeae6881919fca0ac0046ff4eb`; criado em 2026-12-03; 24,024 s; MP3, 24 kHz, mono; SHA-256 `1e887b56b0438d0d72da0bfa9598081ca1ef8a4376ebdaed53710f8311bce46f`.
- `Varginha_Onyx_Teste_Inquerito.mp3` — Library `libfile_b4c5f9de230881918bdf6046cda3edee`; criado em 2026-12-03; 95,448 s; MP3, 24 kHz, mono; SHA-256 `c47c279787de4023ef24b0958bfce3563458a005b31de83903d8b5fc882150b9`.
- Os dois arquivos foram materializados somente para auditoria técnica; não foram concatenados, editados, incorporados à timeline ou promovidos a master.
- Os arquivos não carregam receipt completo de provider, modelo, voice ID formal, parâmetros, SHA do roteiro e autorização de release. O nome `Onyx` é evidência parcial de intenção, não prova suficiente para produção.

### Reconciliação

A afirmação “a voz já foi gerada uma vez” não identifica a voz da prévia R2 como Onyx. A evidência disponível registra Qwen na primeira frase regenerada e preservação do restante; os dois samples nomeados Onyx são testes separados, sem vínculo ou receipt completo. Isso não comprova um master longform. A rota histórica `episode-005 / Gemini / Charon` permanece isolada e não será reutilizada.

O lock longform mantém a referência Qwen V2 como `APROVADO somente como referência criativa curta`; exige receipt verificável de narração master com provider, modelo, voice ID, parâmetros, duração, hashes e probe técnico, e proíbe fallback silencioso. Os samples nomeados Onyx não são selecionados para o novo candidato. O áudio Charon do `episode-005` não será importado para Varginha, porque a lane curta e seus ativos estão explicitamente isolados.

### Estado após a auditoria

- **IMPLEMENTADO:** evidência do GitHub, artifacts, dois samples Onyx, três referências Qwen e dois samples/montagens históricos adicionais da Library reconciliados; HEAD e lock registrados.
- **TESTADO:** buscas de paths e artifacts; materialização somente para auditoria; `ffprobe` e SHA-256 dos cinco samples conferidos; extração/comparação limitada da V8.
- **VALIDADO:** Qwen é a referência vocal documentada; a tomada MP3 recuperada não foi comprovada como o áudio incorporado na V8 e os dois samples nomeados Onyx não têm identidade de voz verificável.
- **APROVADO:** preservação dos dois samples originais; nenhum áudio foi copiado para produção, renomeado, promovido ou reutilizado.
- **HOLD:** localizar o receipt ou a tomada exata usada na V8/R2 e reconciliá-la com o roteiro; as referências curtas não são master.
- **BLOCKED:** gerar TTS adicional, concatenar samples, atribuir Onyx à prévia R2, montar captions/timeline, renderizar ou publicar Varginha enquanto o receipt e o mapeamento de roteiro não estiverem completos.


## Reconciliação adicional — Qwen V2 em prévias aprovadas V9–V11 (2026-12-04)

Busca no histórico acessível da conversa do Gordão encontrou registros de 2026-12-03 afirmando que o pacote privado da voz foi localizado, que o modelo exato Qwen V2 e seus arquivos foram carregados localmente e que a prévia narrada do B5 foi aprovada. O mesmo histórico registra a integração da voz nas prévias V9 e posteriores.

Essa evidência comprova o histórico de uso/aprovação no nível documental da conversa, mas não substitui um receipt técnico independente: o nome do arquivo do modelo, provider formal, voice ID, parâmetros, SHA do roteiro e localização persistente do pacote não foram recuperados. O pacote bruto não foi encontrado na árvore pública do GitHub nem como arquivo persistente da Library.

Pré-vias preservadas e materializadas somente para auditoria:

| Arquivo | Library file ID | Duração | Vídeo | Áudio | SHA-256 |
|---|---|---:|---|---|---|
| `Varginha_0001_B01_a_B05_Montagem_Corrida_V9.mp4` | `libfile_b408aa7a4ef08191b1dc437ed8564657` | 52,600 s | H.264, 1920×1080, 24 fps | AAC, 48 kHz, estéreo | `aa44dd555351587b64b773f54215ea25182a4e1b3d3142be3a9c969d4f9a1f61` |
| `Varginha_0001_B01_a_B06_Montagem_Corrida_V10.mp4` | `libfile_8ceed9e9ab84819182c4ef554b42ac4a` | 61,250 s | H.264, 1920×1080, 24 fps | AAC, 48 kHz, estéreo | `2b1661e4cb4fe3d631478b43e4d6e3b9a9cd298b4a6045aff392c9fa30635605` |
| `Varginha_0001_B01_a_B07_V11_Master.mp4` | `libfile_f349f7529f7c819186a81aacea62a4ae` | 74,583 s | H.264, 1920×1080, 24 fps | AAC, 48 kHz, estéreo | `d7afbccaec6f96e5d5b47f916acd24219a5e9db14017288279b0c9aad379fa1c` |

O áudio embutido da V11 foi extraído sem recodificação para auditoria: AAC, 48 kHz, estéreo, 74,583 s, SHA-256 `3ed6422fbeda458f4769ea556e33f204c1d8fae3cec1a1318d7fd7a42b18c809`. Essas prévias comprovam áudio Qwen no histórico aprovado, mas não são narração master de 8–10 minutos.

### Estado desta reconciliação

- **IMPLEMENTADO:** evidência histórica Qwen V2 e três prévias aprovadas registradas.
- **TESTADO:** hashes, duração, codecs, resolução, frame rate, sample rate, canais e extração de áudio.
- **VALIDADO:** Qwen V2 foi usado em prévias curtas aprovadas; o pacote bruto, o receipt completo e o master longform continuam não localizados.
- **APROVADO:** preservação de V9–V11; nenhuma prévia foi promovida a master ou usada para sobrescrever V8.
- **HOLD:** pacote/modelo Qwen V2, receipt técnico e narração integral de aproximadamente 9 minutos.
- **BLOCKED:** novo TTS, montagem integral, captions, render e publicação.

**Próximo passo único:** recuperar do ambiente local do Gordão o pacote/modelo Qwen V2 ou o receipt completo usado nas prévias aprovadas.



## Reconciliação final da busca canônica — master Qwen V2 ausente no GitHub (2026-12-04)

A árvore pública de `main` foi verificada diretamente após o HEAD
`e99cf54a267c988cf15a74418d736a1f8615b805`. A busca no código por
`Qwen V2`, `NARRATION_MASTER`, `Varginha 0001`, `voice_evidence`,
`voice`, `varginha`, `audio`, `narration` e `longform` não localizou
artefato de Varginha/Qwen.

A pasta `episodes/episode-005` contém somente o fluxo histórico do caso
Stanislav Petrov: `en-US-charon-v1.txt`, `tts-call-record.json` com
`microsoft_edge_tts`/ `en-US-ChristopherNeural` e
`production-record.json`. Esses arquivos não são Varginha, não são Qwen V2
e não podem ser usados como fallback ou como prova do master.

- **IMPLEMENTADO:** busca canônica do repositório e registro da ausência do master.
- **TESTADO:** leitura direta dos três artefatos históricos encontrados e conferência do HEAD.
- **VALIDADO:** o GitHub não contém pacote Qwen V2, receipt completo ou narração master Varginha.
- **APROVADO:** nenhum ativo histórico foi promovido; o relatório persistente de auditoria foi atualizado para a versão 7.
- **HOLD:** recuperação do pacote/configuração privada Qwen V2 ou receipt completo das prévias V9–V11.
- **BLOCKED:** TTS longform, mixagem, captions, timeline, render e publicação.

**Próximo passo único comprovável:** materializar o pacote/configuração original Qwen V2
ou um receipt `NARRATION_MASTER` completo; sem isso, não executar áudio novo.


## Reconciliação do pacote privado de trava Qwen V2 — 2026-12-04

A busca autorizada no inventário da Library localizou e materializou somente para auditoria
`Because_Of_This_Piloto_0001_Trava_Voz.zip` (`libfile_3fee6b0d277c8191bc73b4f344aa4b24`,
507995 bytes). SHA-256 do ZIP:
`7b2fb5c14552f57b156fad8c4c5fca7083169f7319ee29e7e5597ce893ab7068`.

### Evidência do pacote

- `perfil-de-voz.json`: perfil `bot-longform-en-us-qwen-v2`; provider `qwen3_tts_local`;
  modelo `Qwen/Qwen3-TTS-12Hz-1.7B-Base`; revisão
  `fd4b254389122332181a7c3db7f27e918eec64e3`; condicionamento por referência de áudio
  e transcrição; fallback, produção e publicação desativados.
- `privado/referencia-aprovada.wav`: PCM16, mono, 24 kHz, 14,160 s; SHA-256
  `222b46c124e27b50dddbb1d8792fb4a179a038435d35c9905fe7ad7f87d1a596`, coincidente
  com o hash declarado.
- `privado/referencia-transcricao.txt`: SHA-256 observado
  `f378c1d239d5c38bbe9cf955faf1257d8eba97af8e3c322cd1b68ac6fe9985e7`, coincidente
  com o manifest.
- `trava-de-voz.patch`: preflight somente leitura; não renderiza nem autoriza publicação.
- O ZIP não contém pesos `model.safetensors`, tokenizer, `NARRATION_MASTER`,
  `artifact_class` ou faixa longa. Os hashes do modelo/tokenizer são declarações do
  perfil; os arquivos correspondentes não foram materializados nem verificados.

### Conflito reconciliado

`piloto-0001.json` preserva uma meta histórica de 13–15 minutos. A decisão explícita
mais recente do usuário e o lock longform vigente determinam 8–10 minutos, com alvo
operacional aproximado de 540 s. O valor de 13–15 não é parâmetro de produção.

### Estado após esta reconciliação

- **IMPLEMENTADO:** pacote privado localizado, materializado em área de auditoria e registrado por ID, conteúdo e hashes.
- **TESTADO:** listagem ZIP, SHA-256 do pacote, hashes da referência/transcrição, `ffprobe` do WAV e leitura dos manifestos/patch.
- **VALIDADO:** o perfil técnico Qwen V2 está comprovado no pacote e a referência curta corresponde aos hashes declarados; Onyx não é a voz selecionada.
- **APROVADO:** somente a referência curta Qwen V2 e a preservação do pacote histórico; nenhum áudio foi promovido.
- **HOLD:** pesos do modelo/tokenizer, receipt dos parâmetros de geração, hash do roteiro associado e áudio integral.
- **BLOCKED:** TTS longform, mixagem, captions, timeline, render, dispatch e publicação; o pacote não satisfaz `NARRATION_MASTER` de 8–10 minutos.

**Próximo passo único comprovável:** recuperar no ambiente do Gordão os pesos Qwen e o receipt da geração, ou uma faixa integral com `artifact_class=NARRATION_MASTER`, hash do roteiro, parâmetros, probe técnico e duração de 8–10 minutos.

---

## Reconciliação da aprovação do teste de voz Qwen V2 — 2026-12-05

A aprovação explícita mais recente do usuário foi registrada para o artefato curto
`VARGINHA_0001_Qwen_V2_Teste.wav`. Esta decisão é uma aprovação do teste vocal e da
referência criativa; ela não é uma aprovação de narração master longform.

### Evidência

- Arquivo: `VARGINHA_0001_Qwen_V2_Teste.wav`.
- Receipt: perfil `bot-longform-en-us-qwen-v2`, provider `qwen3_tts_local`,
  modelo `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, revisão
  `fd4b254389122332181a7c3db7f27e918eec64e3`.
- Duração: 71,2 s; PCM16 WAV; mono; 24 kHz; 1.708.800 frames;
  3.417.644 bytes.
- SHA-256 do áudio:
  `cb609ffab6fe8bde52913e75652b085f6fe98d4e5d34690605cbb71d22ff6e8a`.
- Fallback: desativado/não utilizado; production enablement: false;
  publication enablement: false.
- Artefatos persistentes: Library
  `libfile_d2ed90ac789c8191838db26020af012f` (áudio),
  `libfile_a7a3b9d4f70c81918839bc6eed94c047` (receipt) e
  `libfile_46a69111705c8191a78991c7ff809115` (QA).

### Reconciliação de estado

- **IMPLEMENTADO:** aprovação e receipt do teste registrados no repositório.
- **TESTADO:** probe técnico e SHA-256 do artefato registrados.
- **VALIDADO:** a aprovação está limitada ao teste curto; introdução, clipes, logo,
  montagem e demais ativos aprovados não foram alterados.
- **APROVADO:** Qwen V2 como referência vocal e o teste curto acima.
- **HOLD:** narração integral de 8–10 minutos, hash do roteiro associado, mix final
  e receipt `NARRATION_MASTER`.
- **BLOCKED:** dispatch TTS longform, timeline, captions, render, release e
  publicação até a existência do receipt master e dos demais gates longform.

Onyx permanece histórico e não pode ser usado como fallback. Charon e qualquer outra
voz permanecem fora deste candidato. Esta seção é aditiva: preserva os registros
anteriores e não altera o lock longform `069dcea3ff1d6bb576889c039e138a4a3895b984`.


### Proveniência da reconciliação

- Esta atualização documental está sendo validada no PR #322, originado do HEAD live `9ff7434ffad7658a8b0656e9c5fbca28c494f894`.
- O PR altera somente a memória canônica; não altera o lock, a Engine V2.1, a fila serial ou ativos audiovisuais.

## Decisão de seleção visual do novo candidato — 2026-12-05

A direção visual do arquivo de referência `214973.mp4` foi aceita como **nível de acabamento**, sem promover o vídeo ou qualquer frame a ativo do episódio. O novo pacote visual de Varginha deve usar materiais alternativos com qualidade e linguagem equivalentes, mantendo a classificação de cada plano e o disclosure quando houver reconstituição ou reconstrução ilustrativa.

### Brief operacional

- Formato de trabalho: 16:9, 1920×1080, 24 fps, composição documental cinematográfica.
- Fotografia: imagem realista, escala humana, profundidade e movimento discretos, transições suaves e continuidade entre planos.
- Design editorial: mapas funcionais, lower thirds, fonte de origem, datas e classificações visuais com hierarquia consistente.
- Cor: base sóbria e natural, preto/carvão para informações, vermelho usado somente como acento narrativo controlado.
- Classificações permitidas: contexto geográfico, reconstituição dramatizada e reconstrução ilustrativa, sempre explicitadas quando aplicável.
- Seleção: usar candidatos alternativos próximos desse nível, com licença, proveniência, hash, probe técnico e adequação ao beat registrados antes da timeline.
- Regra de decisão: imagens originais do pacote histórico não são candidatas do novo corte. Permanecem preservadas para auditoria e rollback histórico.

### Estado

- **IMPLEMENTADO:** decisão de seleção visual e briefing técnico registrados no estado canônico.
- **TESTADO:** duração, resolução, codec, taxa de quadros, áudio e SHA-256 do arquivo de referência conferidos.
- **VALIDADO:** `214973.mp4` é referência de acabamento e linguagem, não ativo de produção.
- **APROVADO:** nível visual da referência e uso de materiais alternativos como direção do novo candidato.
- **HOLD:** seleção dos candidatos alternativos, direitos, continuidade por beat e aprovação final do usuário.
- **BLOCKED:** timeline, render, dispatch e publicação até os beats, direitos e áudio longform passarem pelos gates.

Esta decisão não altera a introdução aprovada nem promove clipes históricos automaticamente. Qualquer substituição da introdução exige decisão específica vinculada à versão e ao hash.

**Próximo passo único comprovável:** montar um inventário de candidatos alternativos por beat, começando pelos blocos que exigem cidade, mapa, reconstituição das três testemunhas, documentos e escola, com licença e proveniência registradas antes de qualquer seleção final.

## Inventário de candidatos visuais alternativos V1 — 2026-12-05

**Data:** 2026-12-05  
**Projeto:** Because Of This Stories  
**Formato:** documentário longo em inglês americano, 16:9  
**Referência de nível:** `214973.mp4`  
**Estado:** HOLD para download, probe, auditoria de direitos, continuidade e aprovação por beat

## Regra de uso

As páginas abaixo são candidatos de pesquisa. Nenhum item foi baixado, selecionado para timeline ou aprovado para produção.

Antes de qualquer uso, registrar o arquivo exato e seu SHA-256, resolução, duração, fps, licença visível, autor, URL, data de captura, presença de pessoas/logotipos, classificação visual, adequação ao texto e crédito. A licença da plataforma não elimina direitos de imagem, marcas, arquitetura ou outros direitos de terceiros.

A referência visual exige composição documental cinematográfica, natural-color, 16:9, movimento motivado, transições discretas, lower thirds funcionais e vermelho como acento controlado. Nenhum candidato pode sugerir que uma reconstituição seja registro da captura, do transporte ou da criatura.

## Candidatos

| ID | Beat | Candidato | Fonte e metadados publicados | Classificação | Adequação | Risco / decisão |
|---|---|---|---|---|---|---|
| AV-01 | B1, B8 | Aerial View of a Bustling Brazilian City at Twilight | Pexels, Melquizedeque Almeida. 3840×2160, 16:9, 29 s, 59.94 fps. [Página](https://www.pexels.com/video/aerial-view-of-a-bustling-brazilian-city-at-twilight-36410112/) | Contexto geográfico | Cidade brasileira para abertura e fechamento | HOLD. Confirmar cidade, marcas e data |
| AV-02 | B1, B8 | Belo Horizonte Aerial Cityscape in Brazil | Pexels, Malcoln Oliveira. 3840×2160, 16:9, 1min40, 29.97 fps. [Página](https://www.pexels.com/video/belo-horizonte-aerial-cityscape-in-brazil-34369280/) | Contexto geográfico | Escala urbana brasileira para localização | HOLD. Não apresentar Belo Horizonte como Varginha |
| AV-03 | B2 | Women Walking on the Field | Pexels, KoolShooters. 3840×2160, 16:9, 7 s, 25 fps. [Página](https://www.pexels.com/video/women-walking-on-the-field-8529263/) | Reconstituição dramatizada | Movimento de três pessoas visto de costas | HOLD. Avaliar rostos, figurino e associação às testemunhas |
| AV-04 | B2, B6 | Woman Walking on the Grass Field | Pexels, Yan Krukau. 3840×2160, 16:9, 11 s, 25 fps. [Página](https://www.pexels.com/video/woman-walking-on-the-grass-field-5479756/) | Reconstituição dramatizada | Caminhada e percepção em ambiente aberto | HOLD. Não representar testemunha identificada |
| AV-05 | B3 | Man Reading Newspaper | Pexels, Coverr. 1920×1080, 16:9, 20 s, 25 fps. [Página](https://www.pexels.com/video/man-reading-newspaper-854123/) | Reconstrução ilustrativa | Circulação de informação sem reproduzir página histórica | HOLD. Auditar marcas e manchetes visíveis |
| AV-06 | B3 | Woman Reading a Newspaper | Pexels, Pavel Danilyuk. 3840×2160, 16:9, 20 s, 25 fps. [Página](https://www.pexels.com/video/woman-reading-a-newspaper-8345029/) | Reconstrução ilustrativa | Alternativa 16:9 com espaço editorial | HOLD. Confirmar jornal e direitos de imagem |
| AV-07 | B4, B7 | A Person Checking the Documents | Pexels, cottonbro studio. Página identificada como livre para uso. [Página](https://www.pexels.com/video/a-person-checking-the-documents-8371858/) | Reconstrução ilustrativa | Arquivos e investigação sem mostrar captura | HOLD. Não inserir texto inventado nem rotular como IPM |
| AV-08 | B5 | Vintage Desk with Typewriter and Papers | Pexels, utopia 36. 1920×1080, 16:9, 14 s, 25 fps. [Página](https://www.pexels.com/video/vintage-desk-with-typewriter-and-papers-30117914/) | Reconstrução ilustrativa | Textura de investigação e documentos | HOLD. Conferir objetos e anacronismo |
| AV-09 | B5, B7 | Close-Up of Hands Flipping Through Old Documents | Pexels, utopia 36. Página identificada como livre para uso. [Página](https://www.pexels.com/video/close-up-of-hands-flipping-through-old-documents-30117908/) | Reconstrução ilustrativa | Detalhes de papel e busca documental | HOLD. Papéis não são autos oficiais sem fonte |
| AV-10 | B4, B5 | A Person Finding a Document | Pexels, Kaboompics. 4096×2160, 16:9 equivalente após reenquadramento, 16 s, 25 fps. [Página](https://www.pexels.com/video/a-person-finding-a-document-7710452/) | Reconstrução ilustrativa | Ação de pesquisa para reportagem e investigação | HOLD. Reenquadramento e elementos de escritório pendentes |
| AV-11 | B5, B7 | Person Looking at Files Inside a Cardboard Box | Pexels, cottonbro studio. Página identificada como livre para uso. [Página](https://www.pexels.com/video/person-looking-at-files-inside-a-cardboard-box-8371852/) | Reconstrução ilustrativa | Arquivo físico e pesquisa investigativa | HOLD. Não criar etiquetas nem atribuir a caixa ao STM |
| AV-12 | B4, B5 | Documents on Table | Pexels, Musko io. Página identificada como livre para uso. [Página](https://www.pexels.com/video/documents-on-table-13892561/) | Reconstrução ilustrativa | Plano de apoio para documentos e transições | HOLD. Probe e marcas visíveis pendentes |

## Licença de pesquisa

As páginas Pexels consultadas exibem uso gratuito. A licença oficial informa uso gratuito, inclusive comercial, sem atribuição obrigatória. Direitos de pessoas, marcas e outros elementos retratados precisam ser conferidos individualmente.

- [Licença oficial Pexels](https://www.pexels.com/legal-pages/license/)
- [Uso comercial e direitos de terceiros](https://help.pexels.com/hc/en-us/articles/360042295214-Can-I-use-the-photos-and-videos-for-a-commercial-project)

## Cobertura por beat

- **B1:** AV-01 ou AV-02, com AV-07 como investigação ilustrativa.
- **B2:** AV-03 e AV-04 como reconstituição identificada.
- **B3:** AV-05 ou AV-06 como circulação jornalística reconstruída.
- **B4:** AV-07 e AV-10 para alegações e expansão narrativa, sem representar captura.
- **B5:** AV-08, AV-09, AV-11 e AV-12 para documentos e investigação.
- **B6:** AV-04 como ambiente e percepção, condicionado a tratamento sóbrio e disclosure.
- **B7:** AV-07, AV-09 e AV-11 para contraste entre testemunho, arquivo e ausência de prova pública.
- **B8:** AV-01 ou AV-02 para cidade e memória cultural.
- **B9:** reutilizar somente itens cuja função narrativa e não reutilização forem aprovadas no dossiê final.

## Estado

- **IMPLEMENTADO:** inventário inicial de 12 candidatos alternativos ligado aos nove beats.
- **TESTADO:** páginas de origem, metadados publicados e licença da plataforma consultados.
- **VALIDADO:** candidatos são contexto ou reconstrução e não representam prova do caso.
- **APROVADO:** estratégia de pesquisa em materiais alternativos gratuitos alinhados ao nível de `214973.mp4`.
- **HOLD:** download, hash do arquivo, probe técnico, direitos de terceiros, continuidade, seleção final e aprovação do usuário.
- **BLOCKED:** timeline, render, dispatch e publicação.

**Próximo passo único comprovável:** baixar somente os candidatos aprovados na triagem editorial, registrar hashes e executar auditoria individual de direitos antes da montagem.
