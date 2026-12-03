# Proposal

## Why

Depois que o usuário escolhe o caminho `full`, o passo 8 da triagem manda o agente iniciar o primeiro passo, `/egm-openspec:explore`. Essa skill tem `disable-model-invocation: true`, como `review-spec`, `review-tasks` e `init`: a ferramenta `Skill` recusa a chamada e diz para não reproduzir o fluxo por outro meio. O agente tenta, falha e só então pede ao usuário que digite o comando. A trava é de propósito (o fluxo completo gasta tempo e tokens), então o certo é a triagem entregar o comando, não tentar iniciá-lo.

## What Changes

- O passo 8 da triagem distingue os dois tipos de primeiro passo: um workflow do OpenSpec (propose), que a triagem inicia como hoje, e uma skill deste plugin (`/egm-openspec:explore`), que a triagem nunca chama com a ferramenta `Skill`. Para a skill do plugin, a triagem mostra o comando pronto para digitar, com o pedido do usuário como argumento, e para.
- A triagem não reproduz o fluxo da skill do plugin por outro meio (ler o `SKILL.md` e seguir os passos).

## Capabilities

### New Capabilities

### Modified Capabilities
- `openspec-workflow-handoff`: requisito novo para a entrega das skills do plugin ao usuário.

## Impact

- `skills/triage/SKILL.md`: passo 8.
- Sem mudança nas skills `explore`, `review-spec`, `review-tasks` e `init`, que continuam com `disable-model-invocation: true`.
