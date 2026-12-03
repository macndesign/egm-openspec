# Tasks

## 1. Pré-requisito

- [x] 1.1 Conferir que a change `workflow-neutral-openspec-commands` foi arquivada e que `openspec/specs/openspec-workflow-handoff/spec.md` existe; se não existir, parar e arquivar aquela change primeiro

## 2. Referência e triagem

- [x] 2.1 Adicionar a linha do archive à tabela de `references/openspec-workflows.md` (skill `.claude/skills/openspec-archive-change/SKILL.md` -> `/openspec-archive-change`; comando `.claude/commands/opsx/archive.md` -> `/opsx:archive`), citar o archive na frase de abertura e trocar o exemplo "(explore, archive...)" da seção "No form found" por "(explore, sync...)"; conferir os nomes com `WORKFLOW_TO_SKILL_DIR` em `dist/core/profile-sync-drift.js` do pacote do OpenSpec
- [x] 2.2 Acrescentar "-> archive" depois de apply nas linhas `openspec`, `openspec-review` e `full` da tabela "Next step for each path" em `references/triage-criteria.md`, e citar archive na frase sobre os workflows resolvidos; conferir com `grep -n "archive" references/triage-criteria.md`
- [x] 2.3 Citar archive entre os workflows resolvidos no passo 5 de `skills/triage/SKILL.md`; conferir com `grep -n "archive" skills/triage/SKILL.md`

## 3. README

- [x] 3.1 Acrescentar "→ archive" depois de apply nas três linhas do diagrama do fluxo no `README.md` e citar archive na nota abaixo do diagrama; conferir que `grep -n "openspec-archive-change\|/opsx:archive" README.md` não retorna nada

## 4. Verificação

- [x] 4.1 Rodar `grep -rn "/opsx:archive\|openspec-archive-change" skills references agents README.md` e conferir que só `references/openspec-workflows.md` aparece; conferir que `grep -n "archive" skills/review-tasks/SKILL.md` não retorna nada
- [x] 4.2 Numa cópia temporária deste repositório, rodar `claude -p --plugin-dir <repo> --allowedTools Agent --allowedTools Glob --allowedTools Grep --allowedTools Read --allowedTools "Bash(openspec list:*)" -- "/egm-openspec:triage <pedido que leve a um caminho openspec>"` e conferir que o próximo passo termina com `/openspec-archive-change <change>`; repetir com `.claude/skills/openspec-archive-change/` apagada e conferir a mensagem de workflow não instalado no lugar do archive

## Workflow follow-up

- Arquivar a change depois do merge.
