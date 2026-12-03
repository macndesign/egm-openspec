# Glossário

Um termo, um significado. Cada entrada tem:

- **Termo**: a palavra usada nas specs, no código e nas mensagens.
- **Significado**: uma ou duas frases.
- **Não é o mesmo que**: termos que se confundem com este (opcional).
- **No código**: o tipo, a pasta ou o nome na API, quando existe (opcional).
- **Status**: `confirmado`, ou `a confirmar` para entradas sugeridas por uma ferramenta e ainda não verificadas por uma pessoa.

| Termo | Significado | Não é o mesmo que | No código | Status |
|---|---|---|---|---|
| Elephant | O agente principal da sessão: tem o contexto do projeto e é o único que escreve arquivos. | Goldfish | — | a confirmar |
| Goldfish | Subagente revisor do EGM, só leitura, que começa cada revisão sem histórico da conversa. | Elephant; revisor | `egm:<revisor>` | a confirmar |
| revisor | Uma persona do EGM que revisa um aspecto (zoom out, design, estilo...). Roda como um Goldfish. | lente | `egm-zoom-out`, `egm-design`... | a confirmar |
| lente | A lista de revisores ligados para uma fase, no config. | revisor | `lenses.brainstorm`, `lenses.reviewSpec`, `lenses.reviewTasks` | a confirmar |
| change | Uma mudança proposta no OpenSpec, com proposal, design, specs e tasks. | — | `openspec/changes/<change>/` | a confirmar |
| rodada | Um grupo de revisores despachados juntos, seguido de uma resolução dos achados. | fase | Rodadas A–D no `review-spec` | a confirmar |
| caminho | O nível de processo que a triagem recomenda para um pedido. | fluxo | `direct`, `openspec`, `openspec-review`, `full` | a confirmar |
| achado | Um problema que um revisor aponta, com severidade e trecho afetado. | — | finding | a confirmar |
| padrão (standard) | Documento de referência que o revisor usa para avaliar o alvo. | padrão (valor default) | `Standard:` no prompt; `resources/document_standards/` | a confirmar |
| modo | Como o revisor trabalha: avaliar uma ideia (BRAINSTORM) ou auditar um documento (REVIEW). | modo `quick`/`full` do `review-spec` | `Mode:` | a confirmar |
| artifactDir | Pasta dos arquivos descartáveis das revisões, fora do git. | artefatos do OpenSpec | `.egm/` | a confirmar |
