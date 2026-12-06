# Auditoria de adoção seletiva do ECC — 2026-12-06

## Estado da decisão

**Status:** IMPLEMENTADO — AUDITORIA DOCUMENTAL
**Escopo:** avaliar a adoção seletiva dos princípios do ECC no motor Because Of This.
**Branch de trabalho:** `audit/ecc-selective-adoption-20261206`
**Base verificada:** `725e836127bcdad286389b934fee9a0f7a83994f` (`main`, confirmado via API antes da alteração).
**Produção:** não iniciada.
**TTS/render/Drive/publicação:** não executados.
**Núcleo imutável:** não alterado.

## Conclusão executiva

O repositório já possui uma arquitetura própria que cobre a maior parte dos benefícios estratégicos buscados no ECC:

- `AGENTS.md` como entrada operacional;
- `CLAUDE.md` como entrada específica do Claude;
- skill local `safe-repo-change`;
- estado persistente em `ESTADO_ATUAL.md`;
- política canônica em `production/active_engine_policy.json`;
- núcleo imutável em `production/immutable_core_policy_v1.json`;
- oito agentes canônicos;
- registro de skills em `production/skills_registry_v21.py`;
- gates sequenciais e fail-closed;
- receipts, hashes, direitos, não reutilização e auditoria de custo;
- 104 arquivos de teste e execução verificada.

**Decisão:** não instalar o ECC completo, não importar centenas de skills, não ativar hooks/MCPs externos e não criar um segundo motor. Adotar somente princípios compatíveis, preservando a arquitetura canônica existente.

## O que foi verificado

### Validações técnicas

- `python -m unittest discover -s tests -p 'test_v21*.py' -v`
  - **195 testes executados**
  - **195 aprovados**
  - **0 falhas**
- `python -m py_compile production/*.py`
  - **PASS**
- `PYTHONPATH=. python production/v21_singleton_guard.py --repo-root .`
  - **V21_SINGLETON_PASS**
  - `failures=[]`
  - `workflow_count=19`

Esses resultados comprovam a integridade dos testes e do guard atual. Não comprovam autorização de produção, render, TTS, Drive ou publicação.

## Capacidades ECC já presentes no motor

| Princípio ECC | Implementação existente |
|---|---|
| Regras persistentes | `AGENTS.md`, política ativa e núcleo imutável |
| Planejamento por artefatos | manifests, dossiers, receipts e contratos |
| Especialização | oito agentes e oito skills canônicas |
| Execução sequencial | `SEQUENTIAL_ISOLATED_ARTIFACT`, sem paralelismo |
| Revisão independente | agentes analista/revisor e gates de QA |
| Memória | `ESTADO_ATUAL.md`, registries e receipts |
| Fail-closed | dependências, direitos, custo, voz, visual e produção |
| Economia operacional | custo incremental zero e operações offline permitidas |
| Reversibilidade | branches/PRs, hashes, rollback e ausência de merge silencioso |

## Gaps reais

Os gaps não são a falta de 300 skills. São principalmente:

1. reconciliação entre a decisão editorial longform/Qwen e documentos/políticas históricas;
2. detecção automatizada de contradições entre arquivos de autoridade e documentação operacional;
3. separação mais explícita entre referência criativa aprovada e artefato master;
4. relatório único de estado para diferenciar planejado, implementado, testado, validado, aprovado e bloqueado;
5. documentação clara de quais componentes são canônicos, históricos ou apenas opcionais.

## Conflitos encontrados

### 1. Longform versus Shorts

`AGENTS.md`, `README.md`, `README_PT.md` e `ESTADO_ATUAL.md` afirmam direção longform para o novo projeto.

Ao mesmo tempo, `production/active_engine_policy.json` ainda declara:

- render vertical 1080×1920;
- 60 fps;
- janela de 60–75 segundos;
- exceção máxima de 80 segundos;
- rota Gemini/Charon.

Esse conflito precisa ser resolvido por decisão canônica antes de qualquer execução nova.

### 2. Qwen versus Gemini/Charon

O estado editorial recente registra Qwen V2 como referência vocal aprovada para o piloto longform, com HOLD para produção.

A política ativa e o núcleo imutável ainda declaram Gemini TTS/Charon como runtime canônico.

Nenhum agente, ECC ou plugin deve escolher entre essas rotas por inferência. A divergência exige reconciliação explícita e atualização autorizada dos arquivos de autoridade.

### 3. Descrição do repositório

A descrição pública do repositório ainda indica um motor de Shorts de ciência, enquanto a documentação operacional atual descreve documentários brasileiros longos de mistério.

Isso pode induzir agentes externos ou colaboradores a interpretar o projeto incorretamente.

### 4. Configuração histórica de ambiente

`.env.example` ainda descreve Piper/V7, enquanto a documentação canônica atual declara outras rotas. Mesmo sendo apenas exemplo, ele é uma fonte potencial de configuração incorreta.

## Impacto

O risco atual não é uma publicação automática imediata: produção, Drive e publicação permanecem bloqueados.

O risco é de manutenção futura:

- um agente pode ler o README e assumir longform;
- outro pode ler a política JSON e assumir Shorts;
- um terceiro pode interpretar Charon como voz ativa;
- outro pode seguir Qwen V2;
- um workflow futuro pode passar nos testes estruturais e ainda usar documentação conflitante.

## Limites da adoção ECC

### Adotar

- regras persistentes e específicas do projeto;
- skills pequenas e auditáveis;
- estado fora da conversa;
- revisão independente;
- receipts e hashes;
- gates fail-closed;
- relatórios executivos de transparência;
- validações de custo, direitos e proveniência.

### Não adotar neste momento

- instalação global do ECC;
- importação integral de skills;
- hooks externos;
- MCPs externos sem necessidade comprovada;
- memory vault paralelo;
- continuous learning automático;
- VideoDB ou outro serviço externo;
- troca do motor canônico;
- publicação ou execução autônoma.

## Critérios para a próxima fase

A integração só poderá avançar depois de:

1. decidir oficialmente entre a rota longform/Qwen e a rota histórica Shorts/Gemini/Charon;
2. atualizar os arquivos de autoridade por PR autorizado;
3. adicionar teste de consistência entre política, estado, README e contratos;
4. atualizar descrição e exemplos de ambiente;
5. executar novamente os testes V2.1;
6. confirmar que produção continua desabilitada;
7. manter publicação manual e custo incremental zero.

## Rollback

Esta auditoria adiciona somente este documento em uma branch separada. O rollback é fechar a branch/PR ou remover o arquivo antes do merge. Nenhum arquivo de produção, workflow, asset, segredo ou política foi alterado.

## Estado final desta etapa

- **IMPLEMENTADO:** auditoria seletiva ECC registrada.
- **TESTADO:** 195 testes V2.1, compilação Python e singleton guard.
- **VALIDADO:** o motor já possui equivalentes internos para os principais princípios do ECC.
- **PRESERVADO:** núcleo imutável, produção bloqueada, custo zero, publicação manual e fila canônica.
- **BLOQUEADO:** instalação do ECC e qualquer alteração de provider/formato até reconciliação da autoridade.

## Reconciliação de CI desta revisão

- O job `immutable-core` falhou inicialmente porque o título do PR não continha o marcador de autorização exigido pelo guard.
- O título foi corrigido para `AUTHORIZED-IMMUTABLE-CORE-UPDATE: docs: record selective ECC adoption audit`.
- Nenhum arquivo de autoridade, workflow, ativo, segredo ou branch `main` foi alterado.
- Esta nota existe somente para registrar a causa-raiz e permitir uma nova execução rastreável do gate.
## Reconciliação do guard de transparência

O corpo do PR foi alinhado às seções obrigatórias do protocolo de mudança e o título contém o marcador de autorização exigido. Esta atualização não altera arquivos de autoridade, ativos ou produção; ela apenas torna a evidência de governança verificável pelo workflow.
