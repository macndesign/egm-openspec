# Tasks

Esta change e a `triage-agent-project-root` mudam passos diferentes de `skills/triage/SKILL.md` (6 e 3) e não dependem uma da outra; qualquer uma pode entrar primeiro.

## 1. Definição

- [x] 1.1 Acrescentar ao fim de `references/project-config.md`, depois do passo 5, a seção `## Non-interactive runs (session, not configuration)` (em inglês): a execução é não interativa quando `AskUserQuestion` não está na lista de ferramentas nem na lista de ferramentas adiadas que a sessão mostra (não é preciso chamar o tool search); a seção vale para toda skill, seja qual for a faixa de passos que ela carrega; registrar a versão verificada (Claude Code 2.1.335) e o comando de verificação da Decisão 1 do design. Acrescentar à introdução do arquivo uma frase dizendo que essa seção vale para toda skill. Conferir com `grep -n "Non-interactive runs" references/project-config.md`

## 2. Skills e README

- [x] 2.1 Em `skills/triage/SKILL.md`, trocar o passo 6 por: "6. If the run is non-interactive (read the "Non-interactive runs" section of `${CLAUDE_PLUGIN_ROOT}/references/project-config.md`), do not ask and do not list options: write the log line of step 7 with `"chosen": null` first, then end your output with the `Next step:` line of step 5, and skip step 8. Do not report log-write failures in the output. Otherwise, ask which path to take. The recommended path comes first."; no passo 7, trocar "Write `chosen` after the user answers." por "Write `chosen` after the user answers; in a non-interactive run, step 6 writes it as null." e acrescentar "Append with the Write tool (read the file first if it exists and write it back with the new line); do not use shell redirection."; no passo 5, dizer que o rótulo `Next step:` fica em inglês, como prefixo fixo, e só o texto depois dele segue o idioma do chat; conferir que o passo 6 cita a seção, que o passo 7 cita o caso não interativo e a ferramenta Write, e que o passo 5 fixa o rótulo
- [x] 2.2 Trocar a frase do caso não interativo no passo 5 de `skills/explore/SKILL.md` por "If the run is non-interactive (read the "Non-interactive runs" section of `${CLAUDE_PLUGIN_ROOT}/references/project-config.md`), stop here." e, na seção 2 de `references/resolve.md`, por "If the run is non-interactive (read the "Non-interactive runs" section of `${CLAUDE_PLUGIN_ROOT}/references/project-config.md`), apply nothing and stop after writing the resolution file."; conferir com `grep -rni "non-interactive" skills references` que só aparecem o título da seção, a frase da introdução de `project-config.md` e as citações em `triage`, `explore` e `resolve.md`
- [x] 2.3 No `README.md`, seção "Via SSH", trocar "Em modo não interativo (`claude -p`)" por "Em execução não interativa (`claude -p`, ou qualquer sessão sem `AskUserQuestion`; ver `references/project-config.md`)"; conferir com `grep -n "AskUserQuestion" README.md`

## 3. Verificação

- [x] 3.1 Preparar uma cópia: `cp -R <caminho absoluto deste repositório> "$TMP/x"`, `rm -rf "$TMP/x/.git" "$TMP/x/.egm"` e apagar de `openspec/changes/` toda pasta que não seja `archive`. Em `$TMP/x`, para cada pedido da tabela, rodar `claude -p --plugin-dir <caminho absoluto deste repositório> --allowedTools Agent --allowedTools Glob --allowedTools Grep --allowedTools Read --allowedTools Write --allowedTools "Bash(mkdir:*)" --allowedTools "Bash(openspec list:*)" -- "/egm-openspec:triage <pedido>"` e conferir que a saída termina na linha `Next step:` esperada (rótulo em inglês), sem pergunta ao usuário e sem lista de opções, e que a última linha de `.egm/triage-log.jsonl` tem `"chosen": null`. Se o caminho sair diferente do esperado, registrar e trocar o pedido

  | Pedido | Caminho esperado | `Next step:` esperado |
  |---|---|---|
  | Corrigir um erro de digitação na seção Fluxo do README | `direct` | fazer o trabalho direto |
  | Adicionar o workflow sync (skill openspec-sync-specs, comando opsx:sync) à tabela de references/openspec-workflows.md e oferecê-lo no fim do review-tasks | `openspec` ou `openspec-review` | começa por `/openspec-propose` |
  | Melhorar a experiência do plugin para times grandes | `full` | começa por `/egm-openspec:explore` |

- [x] 3.2 Na mesma cópia, abrir uma sessão interativa com `claude --plugin-dir <caminho absoluto deste repositório>`, rodar a triagem com o pedido `openspec*` da tabela (o pedido do verify saía às vezes como `full`, porque o agente não tinha certeza do nome do workflow; por isso a tabela usa o sync), conferir que ela pergunta qual caminho seguir e cancelar na pergunta

## Workflow follow-up

- Arquivar a change depois do merge.
