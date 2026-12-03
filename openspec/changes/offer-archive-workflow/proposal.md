# Proposal

## Why

O fluxo do plugin termina no workflow apply. Depois da implementação, o usuário precisa lembrar sozinho de arquivar a change, e o plugin não mostra a forma de chamar o workflow archive. A change `workflow-neutral-openspec-commands` criou a referência de workflows só para propose e apply, então o archive ficou de fora.

## What Changes

- A referência `references/openspec-workflows.md` ganha o workflow archive: a skill `openspec-archive-change` e o comando `/opsx:archive`.
- Os caminhos `openspec`, `openspec-review` e `full` passam a terminar com archive, depois do apply, na tabela de próximos passos da triagem.
- A triagem resolve a forma de chamar o archive junto com propose e apply quando mostra o próximo passo.
- O diagrama do fluxo no README mostra archive depois de apply.
- O `review-tasks` continua oferecendo só o apply: o archive vem depois da implementação.

## Capabilities

### New Capabilities

### Modified Capabilities
- `openspec-workflow-handoff`: o plugin passa a indicar também o workflow archive, depois do apply. A capability foi criada pela change `workflow-neutral-openspec-commands`, que precisa ser arquivada antes desta.

## Impact

- `references/openspec-workflows.md`: linha nova na tabela; exemplo de "outros workflows" na seção "No form found".
- `references/triage-criteria.md`: tabela "Next step for each path" e a frase sobre os workflows resolvidos.
- `skills/triage/SKILL.md`: o passo 5 cita archive entre os workflows resolvidos.
- `README.md`: diagrama do fluxo.
- Depende de `workflow-neutral-openspec-commands`: esta change edita arquivos criados ou alterados por ela.
