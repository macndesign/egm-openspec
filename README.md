# egm-openspec (protótipo)

Plugin do Claude Code que junta o [OpenSpec](https://github.com/Fission-AI/OpenSpec) e os revisores
Goldfish do [EGM](https://github.com/google/elephant-goldfish-model):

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

- Claude Code **2.1.271 ou mais novo** (o EGM depende do `omitClaudeMd`).
- Plugin EGM instalado:
  ```bash
  claude plugin marketplace add google/elephant-goldfish-model
  claude plugin install egm@egm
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

## O que ainda não foi testado

- Disparo automático da skill `triage` (calibrar a `description` com uso real).
- `review-tasks` em changes grandes (custo e qualidade dos achados).
- Execução não interativa via SSH.
