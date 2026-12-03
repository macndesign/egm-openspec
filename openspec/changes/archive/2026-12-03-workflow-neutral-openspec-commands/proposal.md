# Proposal

## Why

O plugin manda o usuário rodar `/opsx:propose` e `/opsx:apply`, mas esses comandos só existem quando o OpenSpec entrega os workflows como slash commands. O OpenSpec 1.16 escolhe a forma pela config global `delivery` (`skills`, `commands` ou `both`). Com `delivery: skills`, o padrão neste repositório, o comando indicado pelo plugin não existe e o usuário recebe uma instrução que falha.

## What Changes

- O plugin passa a citar os workflows do OpenSpec pelo nome (propose, apply) e a mostrar a forma de chamar que está instalada, no projeto ou no nível do usuário (`~/.claude/`): a skill (`/openspec-propose`, `/openspec-apply-change`), o comando (`/opsx:propose`, `/opsx:apply`) ou as duas.
- Uma referência nova reúne a tabela de workflows e a regra para descobrir a forma de chamar. As skills e os critérios de triagem passam a apontar para ela, em vez de repetir nomes fixos.
- Quando não há nem a skill nem o comando, o plugin diz qual workflow falta e como instalá-lo, em vez de sugerir um comando inexistente. Se houver arquivos do OpenSpec com nomes desconhecidos, o plugin avisa que a referência está desatualizada e não manda reinstalar.
- O README troca o diagrama do fluxo e o texto para os nomes dos workflows e aponta para a referência, sem repetir os nomes das skills e dos comandos.

## Capabilities

### New Capabilities
- `openspec-workflow-handoff`: como o plugin indica ao usuário o próximo workflow do OpenSpec (propose, apply) de forma que a indicação funcione com qualquer valor de `delivery`.

### Modified Capabilities

## Impact

- `references/triage-criteria.md`: tabela "Next step for each path".
- `skills/review-tasks/SKILL.md` e `skills/explore/SKILL.md`: passo final que oferece o próximo workflow.
- `skills/triage/SKILL.md`: os passos 5 e 8 resolvem a forma de chamar antes de mostrar ou iniciar o próximo workflow.
- `references/openspec-workflows.md`: arquivo novo.
- `README.md`: diagrama e texto do fluxo.
- Sem mudança no contrato com o EGM nem no schema do `.egm-openspec.yaml`.
