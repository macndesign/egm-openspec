# Design

## Context

Hoje as skills do plugin egm-openspec mandam o usuário rodar `/opsx:propose` e `/opsx:apply`. Esses comandos só existem quando o OpenSpec grava os workflows como comandos. Com `delivery: skills`, os comandos não existem e a instrução falha (ver proposal.md, seção Why).

`delivery` é uma config global do OpenSpec (`openspec config`), com os valores `skills`, `commands` ou `both`. O OpenSpec lê essa config quando `openspec init` ou `openspec update` grava os arquivos do projeto.

Fatos verificados no pacote do OpenSpec 1.16 e neste repositório:

- `openspec init --tools claude` grava os workflows no projeto.
- `delivery: skills` grava `.claude/skills/openspec-<nome>/SKILL.md`. Os nomes não seguem um padrão único: `openspec-propose`, mas `openspec-apply-change`.
- `delivery: commands` grava `.claude/commands/opsx/<id>.md`. O usuário chama o comando como `/opsx:<id>`.
- `delivery: both` grava as duas formas.
- O perfil de workflows do OpenSpec define quais workflows o OpenSpec grava. O comando `openspec config profile` liga um workflow no perfil (config global). Depois, `openspec update` grava no projeto os workflows do perfil, no formato de `delivery`, e remove os desmarcados. `openspec update --dry-run --json` mostra o plano sem gravar.
- O comando `openspec list --json` devolve a raiz do projeto em `root.path`. As skills do plugin já rodam esse comando.

Fontes no pacote: `dist/core/update.js` (perfil e `delivery` no `update`), `dist/core/profile-sync-drift.js` (`WORKFLOW_TO_SKILL_DIR`: propose → `openspec-propose`, apply → `openspec-apply-change`) e `dist/core/command-generation/adapters/claude.js` (`.claude/commands/opsx/<id>.md`).

Papéis no plugin:

- O agente `egm-openspec:triage` devolve só o caminho recomendado.
- A skill `triage` roda no agente principal. No passo 5, ela monta e mostra o "Next step" a partir da tabela em `references/triage-criteria.md`. No passo 8, ela inicia o primeiro workflow do caminho que o usuário escolheu, ou pede ao usuário que o digite.
- A skill `review-tasks` oferece o workflow apply no fim. A skill `explore` oferece o workflow propose no fim.

Os caminhos `references/...` são relativos à raiz do plugin. Os caminhos `.claude/...` são relativos à raiz do projeto ou à pasta do usuário (`~/.claude/`), conforme indicado.

## Goals / Non-Goals

**Goals:**
- Mostrar uma forma de chamar que existe, com qualquer valor de `delivery`.
- Deixar os nomes das skills e dos comandos num único arquivo.

**Non-Goals:**
- Mudar o que a skill `triage` faz depois da escolha do usuário. O passo 8 continua iniciando o primeiro workflow do caminho ou pedindo ao usuário que o digite. Só a forma de chamar passa a vir da referência.
- Dar suporte a outras ferramentas além do Claude Code (Codex, Cursor...).
- Ler a config global do OpenSpec (`openspec config get delivery`).

## Decisions

**1. Descobrir pelos arquivos instalados, não pela config global.**
O agente principal verifica com Glob se os arquivos da skill e do comando existem, primeiro no projeto e depois em `$HOME/.claude/`. O Glob recebe caminhos absolutos: o agente expande `~` para o valor de `$HOME`.
- Alternativa: `openspec config get delivery`. Rejeitada: a config global diz como o próximo `init` ou `update` vai gravar, não o que já está instalado. Um projeto criado antes de mudar `delivery` ficaria com a indicação errada.
- Alternativa: sempre mostrar as duas formas, sem descoberta. Rejeitada: mostra um comando que pode não existir e não permite avisar quando o workflow falta.

**2. Uma referência nova, `references/openspec-workflows.md`.**
A referência tem a tabela dos workflows e a regra de descoberta. Ela é escrita em inglês, com passos no imperativo, como as outras referências do plugin. As skills mostram as mensagens no idioma do chat; o texto é livre e o significado segue os cenários da spec. As skills citam a referência como `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`. A tabela cobre só os workflows que o plugin oferece:

| Workflow | Arquivo da skill → o que mostrar | Arquivo do comando → o que mostrar |
|---|---|---|
| propose | `.claude/skills/openspec-propose/SKILL.md` → `/openspec-propose` | `.claude/commands/opsx/propose.md` → `/opsx:propose` |
| apply | `.claude/skills/openspec-apply-change/SKILL.md` → `/openspec-apply-change` | `.claude/commands/opsx/apply.md` → `/opsx:apply` |

Regra de descoberta, para cada workflow:

1. A raiz do projeto é o `root.path` de `openspec list --json` (a pasta que contém `openspec/`).
2. O agente principal procura cada arquivo da tabela na raiz do projeto e depois em `~/.claude/`. Um arquivo encontrado no projeto tem prioridade sobre o mesmo arquivo em `~/.claude/`.
3. Só a skill existe: o plugin mostra a skill. Só o comando existe: o plugin mostra o comando. As duas formas existem: o plugin mostra as duas e diz que fazem a mesma coisa.
4. Uma forma encontrada só em `~/.claude/` aparece marcada como "instalada no nível do usuário".
5. Nenhum arquivo da tabela existe: ver a Decisão 3.

Para iniciar um workflow (passo 8 da `triage`, fim da `explore`), o agente principal usa a skill, se ela existir; senão, o comando. Nos dois casos ele usa a ferramenta Skill. Se a chamada falhar, ele pede ao usuário que digite a forma resolvida. Sem nenhuma forma instalada, ele mostra a mensagem da Decisão 3 e não inicia nada.

Os consumidores da referência são:
- a skill `triage`: no passo 5, resolve todos os workflows que aparecem no "Next step" (propose e apply), inclusive quando a regra de change existente em `triage-criteria.md` indica o apply; no passo 8, resolve o workflow que vai iniciar;
- a skill `review-tasks`: resolve o apply e mantém o argumento `<change>`;
- a skill `explore`: resolve o propose.

Eles citam o workflow pelo nome (propose, apply) e resolvem a forma de chamar pela referência.
- Alternativa: um passo novo em `project-config.md`. Rejeitada: descobrir a forma de chamar um workflow não é carregar a configuração do projeto, e o `project-config.md` trata só do `.egm-openspec.yaml`.
- Alternativa: só trocar `/opsx:` pelos nomes das skills. Rejeitada: quebra quem usa `delivery: commands`.

**3. Sem forma instalada, diferenciar "nomes desconhecidos" de "não instalado".**
Quando nenhum arquivo da tabela existe:
- O agente principal procura arquivos cujo nome contém o id do workflow: `.claude/skills/openspec-<id>*/SKILL.md` e `.claude/commands/opsx/<id>*.md`, no projeto e em `$HOME/.claude/`. Arquivos de outros workflows (explore, archive...) não contam. Se achar algum arquivo, o plugin diz que há arquivos do OpenSpec para esse workflow com nomes que a referência não conhece (referência verificada no OpenSpec 1.16), mostra os nomes achados e não sugere reinstalar.
- Se não achar nenhum arquivo, o plugin nomeia o workflow que falta e indica: rodar `openspec config profile`, ligar o workflow e depois rodar `openspec update` na raiz do projeto.
- Alternativa: instrução em texto ("rode o workflow propose do OpenSpec"). Rejeitada: o usuário não sabe o que digitar.
- Alternativa: parar e perguntar ao usuário. Rejeitada: não há escolha a fazer; o workflow precisa ser instalado.

**4. O README usa só os nomes dos workflows.**
O diagrama do fluxo no README mostra `propose` e `apply` e aponta para `references/openspec-workflows.md`. O README não repete os nomes das skills nem dos comandos.
- Alternativa: repetir a tabela no README. Rejeitada: cria uma segunda cópia dos nomes, e nenhuma verificação pega a divergência entre as duas.

## Risks / Trade-offs

- [O OpenSpec muda os nomes ou as pastas numa versão futura] → A busca da Decisão 3 detecta arquivos do OpenSpec com nomes desconhecidos e avisa que a referência está desatualizada, sem mandar reinstalar. A correção é só em `openspec-workflows.md`.
- [Uma forma no nível do usuário (`~/.claude/`) é de uma versão diferente da do projeto] → O plugin marca a forma como "instalada no nível do usuário", para o usuário saber de onde ela vem.
- [Um arquivo de uma versão antiga do OpenSpec passa na verificação] → Limitação aceita: o plugin verifica só se o arquivo existe e não lê o conteúdo. `openspec update` atualiza os arquivos.
- [Mais leituras de arquivo] → A triagem verifica o propose e o apply; `review-tasks` verifica o apply; `explore` verifica o propose. São até quatro verificações por workflow (skill e comando, no projeto e em `$HOME/.claude/`), mais a busca da Decisão 3 só quando nada é achado.
- [Ler `$HOME/.claude/` pode pedir permissão ao usuário, porque fica fora do projeto] → Aceito. Se o usuário negar, o agente usa só o resultado do projeto.
- [Iniciar pela ferramenta Skill um workflow instalado só como comando (`.claude/commands/opsx/`) não foi verificado, nem o passo 11 da `explore`] → O fallback cobre a falha: o agente pede ao usuário que digite a forma resolvida. A instalação deste projeto usa skills.
- [O passo 1 da skill `explore` continua citando `.claude/skills/openspec-explore/SKILL.md`] → Fora do escopo: a skill lê esse arquivo para seguir a postura do explore do OpenSpec, não para oferecer um workflow. A referência cobre só propose e apply.
