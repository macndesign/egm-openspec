# non-interactive-runs Specification

## Purpose

Define como o plugin reconhece uma execução sem usuário para responder e o que cada skill entrega nesse caso, sem perguntas que ninguém responde.

## Requirements

### Requirement: Reconhecer a execução não interativa
O plugin SHALL tratar a execução como não interativa quando a ferramenta `AskUserQuestion` não estiver disponível. Uma ferramenta encontrável pelo tool search conta como disponível.

#### Scenario: Execução com claude -p
- **WHEN** uma skill do plugin roda em `claude -p`
- **THEN** a skill segue as regras de execução não interativa

#### Scenario: Sessão interativa
- **WHEN** uma skill do plugin roda numa sessão com `AskUserQuestion` na lista de ferramentas ou encontrável pelo tool search
- **THEN** a skill pergunta ao usuário como hoje

### Requirement: Triagem sem pergunta em execução não interativa
Em execução não interativa, a skill `triage` MUST terminar na linha `Next step:` do bloco de recomendação, com o rótulo `Next step:` em inglês, e MUST NOT fazer perguntas nem listar opções para o usuário escolher.

#### Scenario: Caminho openspec em claude -p
- **WHEN** a `triage` roda em `claude -p` e recomenda o caminho `openspec`
- **THEN** a saída termina com `Next step:` e o propose na forma resolvida, sem pergunta ao usuário

#### Scenario: Caminho full em claude -p
- **WHEN** a `triage` roda em `claude -p` e recomenda o caminho `full`
- **THEN** a saída termina com `Next step:` começando por `/egm-openspec:explore`, sem pergunta ao usuário

#### Scenario: Caminho direct em claude -p
- **WHEN** a `triage` roda em `claude -p` e recomenda o caminho `direct`
- **THEN** a saída termina com `Next step:` dizendo para fazer o trabalho direto, sem pergunta ao usuário
