# Tasks

## 1. Referência dos workflows

- [x] 1.1 Criar `references/openspec-workflows.md`, em inglês e com passos no imperativo como as outras referências, com: a tabela da Decisão 2 do design; a regra de descoberta (raiz pelo `root.path` de `openspec list --json`, depois `$HOME/.claude/` como caminho absoluto no Glob); a saída para cada caso (só skill, só comando, as duas, só no nível do usuário); a regra para iniciar um workflow (skill antes do comando, pela ferramenta Skill, e pedir ao usuário que digite se a chamada falhar); a busca de nomes desconhecidos só com o id do workflow e a orientação de instalação da Decisão 3; a versão verificada (OpenSpec 1.16). Conferir a coluna de skills com `ls .claude/skills` e as duas colunas com `WORKFLOW_TO_SKILL_DIR` em `dist/core/profile-sync-drift.js` e o caminho em `dist/core/command-generation/adapters/claude.js` do pacote do OpenSpec (`$(npm root -g)/@fission-ai/openspec` ou, com bun, `~/.bun/install/global/node_modules/@fission-ai/openspec`)

## 2. Skills e critérios

- [x] 2.1 Trocar a tabela "Next step for each path" em `references/triage-criteria.md` para citar os workflows `propose` e `apply` pelo nome e mandar resolver a forma de chamar com `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`; aplicar a mesma regra à frase sobre change existente (o próximo passo dessa change); conferir que `grep -n "/opsx:" references/triage-criteria.md` não retorna nada
- [x] 2.2 Mudar o passo 5 de `skills/triage/SKILL.md` para resolver propose e apply com `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md` antes de mostrar o "Next step", e o passo 8 para iniciar o workflow pela regra da referência e parar com a mensagem de instalação quando não houver forma instalada; conferir que os dois passos citam o arquivo
- [x] 2.3 Trocar a frase da seção "Resolve and close" de `skills/review-tasks/SKILL.md` para oferecer o workflow `apply` resolvido por `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`, mantendo o argumento `<change>` na forma mostrada; conferir que `grep -n "opsx" skills/review-tasks/SKILL.md` não retorna nada
- [x] 2.4 Trocar o passo 11 de `skills/explore/SKILL.md` para oferecer e iniciar o workflow `propose` pela regra de `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`, mantendo as instruções sobre `hypothesis.md` e `brainstorm-summary.md`; conferir que `grep -n "/opsx:" skills/explore/SKILL.md` não retorna nada

## 3. README

- [x] 3.1 Trocar o diagrama e o texto do fluxo no `README.md` para `propose` e `apply`, com um link para `references/openspec-workflows.md` e sem repetir os nomes das skills e dos comandos; conferir que `grep -n "/opsx:\|openspec-propose\|openspec-apply-change" README.md` não retorna nada

## 4. Verificação

- [x] 4.1 Rodar `grep -rn "/opsx:\|openspec-propose\|openspec-apply-change" skills references agents README.md` e conferir que só `references/openspec-workflows.md` aparece. A busca deixa de fora, de propósito, `.claude/skills/openspec-*`: são a instalação do OpenSpec deste projeto, não arquivos do plugin
- [x] 4.2 Conferir que `$HOME/.claude/skills/openspec-*` e `$HOME/.claude/commands/opsx/` não existem (pré-condição dos casos abaixo; se existirem, somar a forma do usuário à saída esperada). Para cada linha da tabela, copiar este repositório para uma pasta temporária com `cp -R` (sem `.git` e `.egm`), apagar da cópia as outras changes ativas (`openspec/changes/offer-archive-workflow/`), aplicar o setup em `.claude/` da cópia e rodar ali `claude -p --plugin-dir <repo> "/egm-openspec:triage Adicionar o workflow archive à referência de workflows e oferecê-lo no fim do review-tasks"`; conferir que o "Next step" (que inclui o propose em todo caminho que não é `direct`) mostra a saída esperada. Se a triagem recomendar `direct`, registrar e repetir com outro pedido que não seja coberto por nenhuma change

  | Caso | Setup em `.claude/` da cópia | Saída esperada para o propose |
  |---|---|---|
  | Só skill | nenhum | `/openspec-propose`, sem `/opsx:propose` |
  | Só comando | apagar `skills/openspec-propose/`; criar `commands/opsx/propose.md` (vazio basta: o teste só confere a existência) | `/opsx:propose` |
  | As duas | criar `commands/opsx/propose.md` | as duas formas, com a nota de que fazem o mesmo |
  | Nome desconhecido | renomear `skills/openspec-propose/` para `skills/openspec-propose-v2/` | aviso de nome desconhecido com `openspec-propose-v2`, sem sugerir `openspec update` |
  | Ausente | apagar `skills/openspec-propose/` | workflow propose ausente, com `openspec config profile` e depois `openspec update` |

- [x] 4.3 Na cópia do caso "Ausente", criar `$HOME/.claude/skills/openspec-propose/SKILL.md` só se ele não existir, rodar o mesmo comando da 4.2 com `--add-dir "$HOME/.claude"` (em `-p` ninguém responde ao pedido de permissão) e conferir que o "Next step" mostra `/openspec-propose` marcado como "instalada no nível do usuário"; apagar a pasta `openspec-propose/` criada e conferir com `ls $HOME/.claude/skills`
- [x] 4.4 Neste repositório, numa sessão interativa com `claude --plugin-dir .`, rodar `/egm-openspec:triage` com o pedido da 4.2, escolher o caminho `openspec` e conferir que a triagem inicia a skill `openspec-propose` e não cita `/opsx:propose`; cancelar o propose antes de criar a change, ou apagar a change criada
- [x] 4.5 Neste repositório, numa sessão interativa, rodar `/egm-openspec:review-tasks workflow-neutral-openspec-commands`, responder `none` na resolução e conferir que a oferta final mostra `/openspec-apply-change workflow-neutral-openspec-commands`

## Workflow follow-up

- Arquivar a change depois do merge.
