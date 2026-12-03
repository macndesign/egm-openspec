# Proposal

## Why

Em `claude -p`, a skill `triage` termina perguntando "Qual caminho você quer seguir?", embora o passo 6 mande parar só com a recomendação. A causa é que o plugin cita "non-interactive run" em três lugares (`triage` passo 6, `explore` passo 5, `resolve.md` seção 2) e não diz em nenhum como o agente reconhece uma execução não interativa. A pergunta não tem quem responda e deixa a saída de scripts e CI ambígua.

## What Changes

- Uma definição única de execução não interativa: a ferramenta `AskUserQuestion` não está disponível (nem na lista de ferramentas nem pelo tool search). Verificado no Claude Code 2.1.335: em `claude -p` a ferramenta não existe.
- Em execução não interativa, a `triage` termina na linha `Next step:` do bloco de recomendação, sem pergunta nenhuma.
- `explore` e `resolve.md` passam a apontar para a mesma definição.

## Capabilities

### New Capabilities
- `non-interactive-runs`: como o plugin reconhece uma execução sem usuário e o que cada skill entrega nesse caso.

### Modified Capabilities

## Impact

- `references/project-config.md`: seção nova com a definição (arquivo listado no critério "Referência compartilhada" do projeto).
- `skills/triage/SKILL.md` passo 6; `skills/explore/SKILL.md` passo 5; `references/resolve.md` seção 2.
