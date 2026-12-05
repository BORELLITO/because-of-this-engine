# Varginha 0001 — Engine V2.1 Longform

## Escopo

Este documento define a lane específica do documentário Varginha 0001 dentro da
única Engine V2.1. Não cria engine, worker, fila ou workflow concorrente.

- episódio: `varginha-0001`;
- lane: `varginha-longform-qwen-v2`;
- idioma: inglês americano;
- formato: longform documental 16:9;
- duração contratual: 480–600 segundos, alvo 540;
- voz: Qwen V2;
- fallback: proibido;
- produção/publicação: desabilitadas até aprovação humana e evidências completas.

## Orquestração serial

O orquestrador reutiliza os oito agentes canônicos em uma única fila. Cada agente
recebe a revisão do artefato anterior; nenhum agente inicia o engine, chama TTS,
renderiza, altera clipes ou publica.

| Ordem | Agente | Entrega | Responsabilidade |
|---:|---|---|---|
| 1 | research_analyst | research_card | fontes, alegações, contradições e perguntas abertas |
| 2 | factual_reviewer | factual_receipt | fato, alegação, hipótese e nível de certeza |
| 3 | story_editorial_agent | script_candidate | gancho, progressão, revelação e pergunta final |
| 4 | rights_provenance_agent | rights_ledger | licença, origem, disclosure e reutilização |
| 5 | visual_continuity_agent | visual_map | contratos de shot, continuidade e veto a preenchimento genérico |
| 6 | timeline_caption_agent | timeline_preflight | duração, áudio, captions e safe zones 16:9 |
| 7 | qa_release_reviewer | qa_receipt | QA factual, visual, áudio, direitos e release |
| 8 | delivery_agent | delivery_package | pacote imutável de entrega sem publicação |

A ordem é implementada por
`production/varginha_longform_contract_v21.py` e auditada por
`production/varginha_longform_orchestrator_v21.py`.

## Ordem de entrada no Runflow

A ordem de execução é uma barreira de segurança, não apenas uma descrição:

1. `qwen_runtime_preflight`: comprova o runtime Qwen V2 no workspace do GitHub;
2. os oito agentes canônicos executam em fila serial, da pesquisa à entrega;
3. `varginha_scoped_guard`: reconcilia o record, receipts, hashes, direitos e estado final.

Se o primeiro passo falhar, a fila de agentes não é iniciada. Nenhuma etapa
pode selecionar Charon, Gemini ou outro fallback para compensar a ausência do
runtime Qwen.

## Barreiras

1. **GitHub-only:** o job precisa pertencer ao repositório canônico e executar no
   GitHub Actions.
2. **Runtime Qwen:** manifesto, runner, modelo, tokenizer, áudio de referência e
   transcrição precisam passar pelos hashes travados.
3. **Contrato longform:** roteiro, narração master, receipts e visual manifest
   precisam existir no pacote Varginha.
4. **Fila serial:** os oito receipts precisam estar na ordem exata, com hash de
   saída e sem paralelismo.
5. **QA e aprovação humana:** mesmo um relatório TESTADO não vira APROVADO
   automaticamente.

## Separação da lane histórica

Varginha não pode entrar nas etapas de:

- checkpoint Charon/Gemini;
- áudio de 60–80 segundos;
- render vertical 1080×1920;
- captions da lane curta;
- fallback de voz;
- download de artefatos de outro episódio.

A rota histórica EP005 permanece preservada para seu próprio ID. O Runflow agora
seleciona o plano pelo episódio e falha fechado quando o pacote Varginha não
possui evidência suficiente.

## Estados

- **IMPLEMENTADO:** contratos, orquestrador, guard, pacote inicial e separação
  de rota.
- **TESTADO:** estrutura, ordem dos agentes, escopo, serialização e bloqueios.
- **VALIDADO:** nenhuma etapa Varginha chama a rota Charon por seleção implícita.
- **APROVADO:** somente a arquitetura do motor e o uso do Qwen V2 como lane.
- **HOLD:** roteiro canônico, runtime Qwen, narração master, visuais, direitos,
  captions, QA e aprovação humana.
- **BLOCKED:** TTS, render, publicação e release até todas as barreiras passarem.

## Rollback

Reverter os commits desta branch remove a lane Varginha integrada sem alterar
ativos históricos, a lane EP005 ou a `main`. Nenhum arquivo audiovisual é
substituído por esta implementação.
