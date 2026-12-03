# Design

## Context

Ver proposal.md, seção Why. Resumo do problema:

- A skill `triage` mostra um bloco de recomendação (passo 5): o caminho recomendado, os critérios com evidência e a linha `Next step:`. Essa linha já diz como seguir em cada caminho: `direct` (fazer o trabalho), `full` (começar por `/egm-openspec:explore`), caminhos `openspec*` (o propose na forma resolvida pela referência `references/openspec-workflows.md`) e, quando não há forma instalada, a mensagem de instalação.
- O passo 6 começa com "Ask which path to take" e só depois diz "In a non-interactive run, stop after the recommendation". Em `claude -p`, a `triage` termina com "Qual caminho você quer seguir?" e uma lista de opções, que ninguém responde.
- O plugin cita "non-interactive run" em três lugares e não diz em nenhum como reconhecê-la: o passo 6 da skill `triage`, o passo 5 da skill `explore` e a seção 2 de `references/resolve.md` (lido pelas skills `review-spec` e `review-tasks`).
- `references/project-config.md` explica como carregar o `.egm-openspec.yaml` (a config do plugin no projeto), em passos numerados. Cada skill carrega uma faixa: a `triage` os passos 1–4; `explore`, `review-spec` e `review-tasks` os passos 1–5.

## Goals / Non-Goals

**Goals:**
- Um sinal verificável para reconhecer a execução não interativa, definido num único lugar.
- Saída da `triage` sem pergunta em execução não interativa.

**Non-Goals:**
- Mudar o que `explore` e `resolve.md` fazem no caso não interativo. O gatilho deles muda junto (passa a ser o sinal da Decisão 1); o comportamento não muda.

## Decisions

**1. O sinal é a ausência da ferramenta `AskUserQuestion`.**
A execução é não interativa quando `AskUserQuestion` não está disponível. "Disponível" quer dizer: está na lista de ferramentas ou na lista de ferramentas adiadas (as que o tool search carrega) que a sessão mostra. O agente olha as duas listas; não precisa chamar o tool search.
Verificado no Claude Code 2.1.335 com `claude -p -- "Answer only yes or no: is a tool named AskUserQuestion in your list of available tools right now?"`, que respondeu "No".
- Alternativa: o agente deduz pelo contexto. Rejeitada: é o comportamento atual, e ele falhou.
- Alternativa: uma chave no `.egm-openspec.yaml`. Rejeitada: o mesmo projeto roda dos dois jeitos.
- Alternativa: um override por execução (variável de ambiente `EGM_OPENSPEC_NON_INTERACTIVE=1` ou argumento da skill), que vence o sinal. Rejeitada por enquanto: nenhum script usa o plugin hoje, e o override acrescenta uma regra de precedência e mais um caso para testar. Reavaliar quando houver um script ou CI que dependa da saída.

**2. A definição fica em `references/project-config.md`, numa seção própria.**
A seção `## Non-interactive runs (session, not configuration)` fica no fim do arquivo, depois do passo 5, fora da numeração. A introdução do arquivo ganha uma frase dizendo que essa seção vale para toda skill. Os três lugares mandam ler essa seção explicitamente, seja qual for a faixa de passos que a skill carrega: o passo 6 da `triage`, o passo 5 da `explore` e a seção 2 de `resolve.md`.
- Alternativa: repetir a regra nos três lugares. Rejeitada: três cópias divergem.
- Alternativa: um arquivo próprio (`references/non-interactive.md`). Rejeitada: mais uma leitura em cada skill para uma regra de três linhas.

**3. Em execução não interativa, rodam os passos 5 e 7 da `triage`; os passos 6 e 8 não rodam.**
O passo 6 passa a começar pela condição. Em execução não interativa, o agente grava primeiro a linha do log (passo 7) com `"chosen": null` e depois mostra o bloco do passo 5, que termina no `Next step:`. Falhas ao gravar o log não aparecem na saída. A ordem importa: num teste em `claude -p`, a triagem imprimiu "Log não gravado" depois do `Next step:`. O log é gravado com a ferramenta Write, não com redirecionamento no shell: em `-p` o redirecionamento exige aprovação e é negado, e nos testes o agente às vezes desistia sem tentar a Write. O rótulo `Next step:` fica em inglês, como prefixo fixo; o texto depois dele segue o idioma do chat. Nos testes, o rótulo às vezes saía traduzido. Sem linha nova na saída. Exemplo de saída em `claude -p`:

```
Triage: openspec (confidence medium)
- breadth: ...
Next step: /openspec-propose, depois /openspec-apply-change <change>
```

- Alternativa: uma linha de ação nova depois do bloco. Rejeitada: repetiria o `Next step:` e poderia divergir dele.
- Alternativa: saída com formato fixo ou JSON para scripts. Rejeitada por enquanto: vira interface pública sem consumidor hoje.
- Alternativa: mostrar os comandos de todos os caminhos. Rejeitada: a triagem recomenda um caminho; o resto é ruído.

## Risks / Trade-offs

- [Sessão interativa em que `AskUserQuestion` foi bloqueada (`--disallowedTools`, regra `deny`, política) ou host sem a ferramenta] → Tratada como não interativa: as skills não perguntam e o `resolve.md` não aplica edições. Aceito: quem bloqueia a pergunta não quer ser perguntado.
- [Host não interativo que expõe `AskUserQuestion`] → A pergunta fica sem resposta, como hoje. Aceito.
- [O caminho não interativo de `explore` e de `resolve.md` (usado por `review-spec` e `review-tasks`) não é testado em `claude -p`] → Só o gatilho deles muda, e um grep confere que os dois citam a seção. Um teste de `review-tasks` em `-p` despacharia dois Goldfish (cerca de 80 mil tokens). Aceito.
- [Outras versões do Claude Code se comportam diferente] → Só a 2.1.335 foi verificada; o README aceita 2.1.271 ou mais nova. Risco aceito e detectado manualmente: a seção registra o comando de verificação para rodar depois de atualizar o Claude Code.
