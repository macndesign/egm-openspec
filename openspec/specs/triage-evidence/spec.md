# triage-evidence Specification

## Purpose

Garante que o agente de triagem tire as evidências dos critérios do projeto do usuário, e não da pasta do plugin, quando os dois ficam em pastas diferentes.

## Requirements

### Requirement: Evidências só da raiz do projeto
O agente de triagem SHALL procurar evidências só dentro da raiz do projeto que a skill `triage` informar. Da pasta do plugin, o agente SHALL ler só o arquivo de critérios.

#### Scenario: Plugin e projeto em pastas diferentes
- **WHEN** a `triage` roda num projeto fora da pasta do plugin
- **THEN** todas as evidências do veredito apontam para arquivos dentro da raiz do projeto

### Requirement: Caminhos relativos à raiz do projeto
O agente de triagem SHALL citar cada evidência com um caminho relativo à raiz do projeto.

#### Scenario: Evidência citada
- **WHEN** o agente marca um critério como `true` com base num arquivo do projeto
- **THEN** a evidência traz o caminho relativo, por exemplo `references/triage-criteria.md`, e não um caminho absoluto
