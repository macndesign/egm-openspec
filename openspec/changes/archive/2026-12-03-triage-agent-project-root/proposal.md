# Proposal

## Why

O agente `egm-openspec:triage` procura evidências na pasta do plugin, não no projeto do usuário. Nos testes em cópias temporárias, ele citou arquivos de `/Users/.../egm-openspec/` (a pasta do plugin) em vez da cópia, e a skill `triage` precisou corrigir o veredito. A causa: a skill manda ao agente o caminho absoluto do arquivo de critérios, que fica no plugin, e não manda a raiz do projeto. Neste repositório o defeito fica escondido, porque o plugin e o projeto são a mesma pasta.

## What Changes

- A skill `triage` passa a mandar ao agente a raiz do projeto (o `root.path` de `openspec list --json`, que ela já roda no passo 2).
- O agente procura evidências só dentro da raiz do projeto. Da pasta do plugin ele lê só o arquivo de critérios.
- As evidências do veredito usam caminhos relativos à raiz do projeto.

## Capabilities

### New Capabilities
- `triage-evidence`: de onde o agente de triagem tira as evidências dos critérios e como ele as cita.

### Modified Capabilities

## Impact

- `skills/triage/SKILL.md` passo 3.
- `agents/triage.md`: seções Input, Steps e Output.
