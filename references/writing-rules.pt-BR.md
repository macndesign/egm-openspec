# Regras de escrita (pt-BR)

Subconjunto de regras inspirado no ASD-STE100 (Simplified Technical English) e adaptado ao
português. **Não** é conformidade com o STE100: a norma é só para inglês e tem um dicionário de
palavras aprovadas que não existe em português. O glossário do projeto ocupa o lugar do dicionário
para os termos de domínio.

Aplique estas regras aos artefatos do OpenSpec. O rigor depende do arquivo:

| Arquivo | Regras que valem |
|---|---|
| `specs/**/spec.md` | Todas |
| `tasks.md` | R1, R2, R3, R5, R6 |
| `proposal.md`, `design.md` | Só R1 e R6 (esses arquivos explicam motivos; frases longas são aceitas) |

## Regras

- **R1. Um termo, um significado.** Use os termos de domínio só como o glossário define. Não use
  sinônimos para a mesma coisa (ex.: "plano" e "contrato" não são intercambiáveis se o glossário
  os separa).
- **R2. Uma ideia por frase.** Em procedimentos e cenários, uma instrução ou uma condição por frase.
  Meta: até 20 palavras.
- **R3. Voz ativa com sujeito explícito.** Escreva "O portal exibe o plano" ou "O beneficiário
  seleciona o plano", e não "O plano é exibido".
- **R4. Sem palavras vagas em requisitos.** Não use "adequado", "quando necessário", "etc.", "e/ou",
  "alguns", "rápido", "amigável". Diga o valor ou a condição.
- **R5. Imperativo nas tarefas.** Comece cada tarefa com um verbo: "Adicionar", "Criar", "Remover",
  "Testar". Use a mesma forma verbal em todo o arquivo.
- **R6. Mantenha as palavras-chave do OpenSpec.** `SHALL`, `MUST`, `WHEN`, `THEN` ficam em inglês,
  como o formato exige.

## Regras para o openspec/config.yaml

Trecho que o `/egm-openspec:init` oferece para mesclar no `openspec/config.yaml`, para que os
comandos do OpenSpec sigam as mesmas regras ao escrever os artefatos:

```yaml
rules:
  specs:
    - Usar os termos de domínio só como o glossário (openspec/glossary.md) define; um termo, um significado
    - Uma ideia por frase; voz ativa com sujeito explícito (sistema, API, usuário)
    - "Não usar palavras vagas: adequado, quando necessário, etc., e/ou, alguns, rápido"
  tasks:
    - Uma instrução por item, começando por verbo no imperativo
```
