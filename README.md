# egm-openspec (protótipo)

Plugin para Claude Code, GitHub Copilot CLI, Antigravity (`agy`) e opencode que junta o
[OpenSpec](https://github.com/Fission-AI/OpenSpec) e os revisores Goldfish do
[EGM](https://github.com/google/elephant-goldfish-model):

- **O OpenSpec é a única fonte da verdade.** Só a change (`proposal`, `design`, `specs`, `tasks`)
  vai para o repositório.
- **O EGM só revisa.** Hipóteses, achados e logs ficam numa pasta descartável (`.egm/` por padrão,
  fora do git).
- **O idioma é configurado por projeto** (`en-US`, `pt-BR`...). Os artefatos seguem `language`; as
  mensagens no chat seguem `chatLanguage` (ou `language`, se vazio). As palavras-chave do OpenSpec
  continuam em inglês.

## Fluxo

```
pedido ──► triage ──┬─ direct ───────────► faz direto
                    ├─ openspec ─────────► propose → apply → archive
                    ├─ openspec-review ──► propose → review-spec → review-tasks → apply → archive
                    └─ full ─────────────► explore → propose → review-spec → review-tasks → apply → archive
```

`propose`, `apply` e `archive` são workflows do OpenSpec. O OpenSpec os instala como skills, como comandos ou
como os dois, conforme a config `delivery`. O plugin descobre a forma instalada no projeto e mostra
a que existe; os nomes e a regra estão em
[`references/openspec-workflows.md`](references/openspec-workflows.md).

| Comando | O que faz |
|---|---|
| `/egm-openspec:init` | Cria `.egm-openspec.yaml`, define o idioma, o glossário e o `.gitignore` |
| `/egm-openspec:triage <pedido>` | Recomenda o caminho. Também dispara sozinho quando você descreve uma feature |
| `/egm-openspec:explore <ideia>` | Explora com o código à mão e depois manda a hipótese para os Goldfish (modo BRAINSTORM) |
| `/egm-openspec:review-spec [change] [quick\|full]` | Revisa o `design.md` (zoom out, comprehension, design critic) |
| `/egm-openspec:review-tasks [change]` | Revisa o `tasks.md` (prontidão para implementar) |

## Pré-requisitos (em cada máquina)

- Claude Code 2.1.271 ou mais novo (o EGM depende do `omitClaudeMd`), GitHub Copilot CLI
  1.0.120 ou mais novo (veja [Copilot CLI](#copilot-cli)), Antigravity CLI (`agy`) /
  Antigravity App / Antigravity for IDEs (veja [Antigravity (`agy`)](#antigravity-agy); o
  Antigravity IDE standalone não expõe `invoke_subagent`), **ou** opencode 1.19.6 (veja
  [opencode](#opencode)).
- Plugin EGM instalado:
  ```bash
  # Claude Code
  claude plugin marketplace add google/elephant-goldfish-model
  claude plugin install egm@egm
  # Copilot CLI (adaptador experimental do EGM)
  copilot plugin install google/elephant-goldfish-model
  # Antigravity (agy)
  agy plugin install https://github.com/google/elephant-goldfish-model
  # opencode (adaptador experimental do EGM; a partir de um clone)
  python3 elephant-goldfish-model/adapters/opencode/install.py ~/egm-opencode
  ```
- OpenSpec CLI instalado e o projeto já com `openspec/` (`openspec init`, feito por você).

## Instalação

### Permanente (marketplace local)

O repositório é também um marketplace (`.claude-plugin/marketplace.json`), com ele mesmo como fonte:

```bash
git clone <este-repo> ~/egm-openspec
claude plugin marketplace add ~/egm-openspec
claude plugin install egm-openspec@egm-openspec
```

O plugin fica em `~/.claude/settings.json` (escopo `user`) e carrega em toda sessão. Para valer só
num projeto, rode o `marketplace add` de dentro dele com `--scope project`. Confira com
`claude plugin list`: o plugin aparece com `Read from: <pasta do clone>`.

Para atualizar: `git pull` em `~/egm-openspec` e reabra o `claude`. Se `claude plugin list`
mostrar uma pasta de cache em vez do clone, rode antes
`claude plugin marketplace update egm-openspec`.

### Só numa sessão (`--plugin-dir`)

Útil para testar uma mudança no plugin sem mexer na instalação:

```bash
cd <projeto>
claude --plugin-dir ~/egm-openspec
```

No primeiro uso em cada projeto: `/egm-openspec:init`.

### Copilot CLI

O Copilot CLI lê o mesmo manifesto (`.claude-plugin/plugin.json`), então o plugin é o mesmo:

```bash
copilot plugin marketplace add ~/egm-openspec
copilot plugin install egm-openspec@egm-openspec
# ou, só numa sessão:
copilot --plugin-dir ~/egm-openspec
```

Para valer só num projeto (e compartilhar com o time), coloque isto no
`.github/copilot/settings.json` do projeto. Quem abrir a pasta e confiar nela recebe o plugin
instalado e ativado só naquele repositório:

```json
{
  "extraKnownMarketplaces": {
    "egm-openspec": { "source": { "source": "github", "repo": "macndesign/egm-openspec" } }
  },
  "enabledPlugins": { "egm-openspec@egm-openspec": true }
}
```

Instalado globalmente, o plugin vale em todos os projetos; para desligá-lo num deles, use
`"egm-openspec@egm-openspec": false` nesse mesmo arquivo.

As skills ficam como `/egm-openspec:triage`, `/egm-openspec:review-spec` etc. O agente de triagem
aparece como `egm-openspec:triage`. Diferenças em relação ao Claude Code:

- O Copilot não substitui `${CLAUDE_PLUGIN_ROOT}` nas skills; elas usam a pasta do plugin
  (a que contém `skills/`).
- Os Goldfish são os agentes `egm:egm-*` do adaptador do EGM para o Copilot (experimental). Eles
  exigem o caminho absoluto da pasta do EGM no prompt; a skill resolve esse caminho com
  `copilot plugin list`.
- O Copilot não lê `~/.claude/skills`; as skills do OpenSpec são procuradas em `.github/skills/` e
  `.agents/skills/` do projeto, e em `~/.copilot/`.
- Execução não interativa (`copilot -p --no-ask-user`) conta como sem `ask_user`.

### Antigravity (`agy`)

O Antigravity lê o `plugin.json` da raiz (enquanto `.claude-plugin/plugin.json` e
`.claude-plugin/agents/triage.md` atendem Claude Code e Copilot CLI):

```bash
agy plugin install ~/egm-openspec
# ou direto do repositório:
agy plugin install https://github.com/macndesign/egm-openspec
# e para validar alterações locais no plugin:
agy plugin validate --strict ~/egm-openspec
```

No Antigravity App e no Antigravity for IDEs, use `/plugin` ou copie o pacote completo para
`~/.gemini/config/plugins/egm-openspec/` (o Antigravity IDE standalone não expõe `invoke_subagent`,
necessário para as revisões Goldfish).

Diferenças em relação ao Claude Code:

- O `agy` não substitui `${CLAUDE_PLUGIN_ROOT}` nas skills; elas usam a pasta dois níveis acima
  do `SKILL.md`.
- Os subagentes são chamados com `invoke_subagent` e sem prefixo de plugin: `triage` para a
  triagem e `egm-zoom-out`, `egm-design` etc. para os Goldfish. A raiz do EGM é resolvida com
  `agy plugin list --json` ou em `~/.gemini/config/plugins/egm`.
- As skills e workflows do OpenSpec são procurados em `.agents/skills/` (legado `.agent/skills/`),
  `.agents/workflows/opsx-*.md` e `~/.gemini/config/skills/`. Como o `agy` não tem ferramenta
  `Skill`, iniciar um workflow do OpenSpec lê o `SKILL.md` ou arquivo de workflow correspondente.
- A ferramenta de pergunta é `ask_question` (no `agy -p` 1.5.25 ela continua na lista de
  ferramentas disponíveis).

### opencode

O opencode não tem registro de agente e comando fornecido por plugin. O adaptador em
`adapters/opencode/` gera um `opencode.json` único (skills, agentes e comandos) que você carrega com
`OPENCODE_CONFIG`. Instale antes o adaptador do EGM; o `--egm-config` aponta para o `opencode.json`
que ele gera.

```bash
git clone https://github.com/google/elephant-goldfish-model
python3 elephant-goldfish-model/adapters/opencode/install.py ~/egm-opencode
python3 adapters/opencode/install.py ~/egm-openspec-oc \
  --egm-config ~/egm-opencode/opencode.json
```

Rode de dentro do projeto:

```bash
cd <projeto>
OPENCODE_CONFIG=~/egm-openspec-oc/opencode.json opencode --agent egm-openspec
```

Valide sem chamar modelo:

```bash
OPENCODE_CONFIG=~/egm-openspec-oc/opencode.json opencode debug config
OPENCODE_CONFIG=~/egm-openspec-oc/opencode.json opencode debug skill
OPENCODE_CONFIG=~/egm-openspec-oc/opencode.json opencode debug agent egm-openspec
```

Diferenças em relação ao Claude Code:

- O opencode não substitui `${CLAUDE_PLUGIN_ROOT}`; os comandos passam `Plugin root: <caminho>`.
- Os comandos usam hífen: `/egm-openspec-init`, `/egm-openspec-triage`, `/egm-openspec-explore`,
  `/egm-openspec-review-spec`, `/egm-openspec-review-tasks`. O agente principal é `egm-openspec` e a
  triagem é o subagente `egm-triage`.
- Os Goldfish são os subagentes `egm-*` do adaptador do EGM (sem prefixo `egm:`), chamados com
  `task` e `subagent_type`; a raiz do EGM vem do `--egm-config` e fica no prompt do `egm-openspec`.
- O opencode lê skills de `.claude/skills/` e `.agents/skills/`, mas não lê `.claude/commands/opsx`;
  os workflows do OpenSpec aparecem como skills (`openspec-propose` etc.).
- A ferramenta de pergunta é `question`; `opencode run` pode não tê-la (execução não interativa).
- O adaptador do EGM é experimental e foi escrito para o opencode 1.18.29; o config gerado foi
  validado no 1.19.6 com `opencode debug` (sem chamadas de modelo).
- O opencode substitui `skills` entre arquivos de config em vez de mesclar: não adicione outro
  `skills` para o mesmo projeto; regenere o config combinado.

Detalhes e limitações: [`references/opencode.md`](references/opencode.md).

### Via SSH

- Rode dentro de `tmux` ou `screen`: as revisões demoram e a sessão não pode cair junto com a
  conexão.
- Em execução não interativa (`claude -p`, ou qualquer sessão sem `AskUserQuestion`; ver
  `references/project-config.md`), as skills só recomendam e geram arquivos de resolução;
  não aplicam correções. Os Goldfish precisam de regras de leitura para os arquivos do EGM, por
  exemplo:
  ```text
  Read(//home/<usuario>/.claude/plugins/cache/egm/egm/*/agents/**)
  Read(//home/<usuario>/.claude/plugins/cache/egm/egm/*/docs/**)
  Read(//home/<usuario>/.claude/plugins/cache/egm/egm/*/resources/**)
  Read(//home/<usuario>/.claude/plugins/cache/egm/egm/*/skills/**)
  ```

## Decisões de desenho

- **Usa os agentes do EGM, não as skills.** As skills do EGM não podem ser chamadas por outra skill
  (`disable-model-invocation`), e ler o `SKILL.md` delas do cache prende o plugin a uma versão.
  Os agentes (`egm:egm-zoom-out` etc.) com o parâmetro `Mode` são a interface mais estável.
- **`egm-style` e `egm-structural` vêm desligados.** Eles funcionam em qualquer idioma; o problema
  é o padrão de documento. Ligue-os em `lenses` no config e eles entram na rodada D do
  `review-spec` (o `egm-structural` também pode entrar no `brainstorm`, onde avalia dívida técnica):
  - o `egm-style` recebe as regras de escrita do projeto como padrão, para revisar contra elas e não
    contra os exemplos em inglês que ele traz;
  - o `egm-structural` roda sem padrão, porque os modelos do EGM não batem com o formato do
    OpenSpec. Sem padrão, ele só confere a hierarquia de títulos e o Markdown.
- **`review-spec` tem modo `quick` (padrão) e `full`.** O EGM manda rodar as etapas em sequência,
  com correção entre elas. O `quick` roda tudo em paralelo e corrige uma vez só: é mais barato,
  com o risco de achados redundantes.
- **A triagem recomenda, mas não executa.** Ela olha o código antes de decidir e, na dúvida,
  recomenda o caminho mais pesado.
- **Regras de escrita inspiradas no ASD-STE100, sem conformidade.** Um subconjunto de regras e um
  glossário por projeto; há arquivos para `en-US` e `pt-BR`. Para outros idiomas, vale só o
  glossário.

## O que já foi testado

Testes feitos neste repositório, com Claude Code 2.1.335, OpenSpec 1.16 e EGM 0.1.1. As changes
arquivadas em `openspec/changes/archive/` registram cada teste nas tarefas de verificação.

- **Fluxo em changes pequenas:** quatro changes passaram por propose, apply e archive. Duas delas
  (`workflow-neutral-openspec-commands` e `triage-non-interactive-stop`) também passaram por
  `review-spec` e `review-tasks`, e os achados dos Goldfish mudaram o design e as tarefas das duas.
  Uma (`offer-archive-workflow`) começou pela triagem.
- **Forma de chamar os workflows do OpenSpec:** a triagem mostrou a forma certa para skill, comando,
  as duas, nome desconhecido, workflow ausente e instalação só em `~/.claude/` (cópias temporárias
  com cada caso).
- **Início de um workflow:** numa sessão interativa, a triagem iniciou a skill `openspec-propose`
  depois da escolha do caminho. A ferramenta Skill também inicia um workflow instalado só como
  comando (`.claude/commands/opsx/`).
- **Triagem em `claude -p`:** nos caminhos `direct`, `openspec` e `full`, a saída termina na linha
  `Next step:`, sem pergunta, e o log grava `"chosen": null`.
- **Projeto fora da pasta do plugin:** o agente de triagem tira as evidências do projeto, com
  caminhos relativos, e não da pasta do plugin.
- **Copilot CLI 1.0.120** (`--plugin-dir`, EGM 0.2.0 instalado com `copilot plugin install`): a
  triagem, o `review-spec quick`, o `review-tasks` e o `explore` (não interativo, sem Goldfish)
  rodaram até o fim. Os Goldfish (`egm:egm-*`) foram
  disparados em paralelo, a raiz do EGM foi resolvida em `~/.copilot/installed-plugins/` e os
  arquivos de resolução foram gravados. Em `copilot -p` o slash command de uma skill com
  `disable-model-invocation: true` não é expandido (o texto vai como prompt comum); para testar,
  mande o modelo ler o `SKILL.md`.

- **Antigravity (`agy` 1.5.25):** `agy plugin validate --strict` passou na raiz do plugin
  (`skills 5 · agents 1`, sem erros nem avisos) e `agy plugin list --json` resolveu o EGM 0.2.0 em
  `~/.gemini/config/plugins/egm`.

- **opencode 1.19.6:** o `opencode.json` gerado pelo adaptador com `--egm-config` foi validado com
  `opencode debug config`, `opencode debug skill` e `opencode debug agent`. As skills (`init`,
  `triage`, `explore`, `review-spec`, `review-tasks`), o `egm-openspec`, o `egm-triage` e os agentes
  do EGM (por exemplo, `egm-zoom-out`) foram descobertos, sem chamadas de modelo.

## O que ainda não foi testado

- No Antigravity (`agy`): instalação via `agy plugin install` e execução ponta a ponta das skills
  (`init`, `triage`, `explore`, `review-spec`, `review-tasks`), além de Antigravity App e
  Antigravity for IDEs.
- No Copilot CLI: `init`, o modo `full`, o `explore` interativo (só o caminho não interativo foi testado) e o uso interativo dos comandos.
- No opencode: execução ponta a ponta de `triage`, `review-spec`, `review-tasks` e `explore`, e o
  disparo real dos Goldfish via `task` (só a configuração foi validada).
- Uso em outros projetos e por outras pessoas, inclusive um projeto em `en-US`.
- Disparo automático da skill `triage` (em todos os testes ela foi chamada pelo comando). Calibrar a
  `description` com uso real.
- `/egm-openspec:explore` e `/egm-openspec:init` pelo comando (o `init` deste repositório seguiu os
  passos da skill à mão).
- `review-tasks` em changes grandes (custo e qualidade dos achados). Nas changes pequenas, cada
  revisor usou de 15 a 90 mil tokens.
- O caminho não interativo de `explore` e de `resolve.md` (só a triagem foi testada em `claude -p`).
- Execução via SSH (`tmux`/`screen`) e em versões do Claude Code anteriores à 2.1.335.
