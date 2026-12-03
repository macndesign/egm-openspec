# Tasks

## 1. Skill e agente

- [x] 1.1 Acrescentar ao passo 3 de `skills/triage/SKILL.md` o item "a raiz do projeto: o `root.path` de `openspec list --json` do passo 2"; conferir com `grep -n "root.path" skills/triage/SKILL.md`
- [x] 1.2 Em `agents/triage.md`: incluir a raiz do projeto na seção Input; no passo 2, procurar só dentro dessa raiz e ler da pasta do plugin só o arquivo de critérios; na seção Output, citar evidências com caminho relativo à raiz; conferir que as três seções citam a raiz do projeto

## 2. Verificação

- [x] 2.1 Numa cópia temporária deste repositório (`cp -R`, sem `.git`, `.egm` e changes ativas), rodar `claude -p --plugin-dir <repo> --allowedTools Agent --allowedTools Glob --allowedTools Grep --allowedTools Read --allowedTools "Bash(openspec list:*)" -- "/egm-openspec:triage Adicionar o workflow verify à referência de workflows e oferecê-lo depois do apply"` e conferir que nenhuma evidência cita o caminho do repositório do plugin e que a saída não traz correção da skill sobre caminhos

## Workflow follow-up

- Arquivar a change depois do merge.
