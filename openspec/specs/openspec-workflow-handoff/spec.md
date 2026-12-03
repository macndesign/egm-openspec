# openspec-workflow-handoff Specification

## Purpose

Garante que o plugin indique o próximo workflow do OpenSpec com uma forma de chamar que está instalada, seja qual for o valor de `delivery` do OpenSpec.

## Requirements

### Requirement: Indicar a forma de chamar que está instalada
Quando o plugin oferece ou inicia um workflow do OpenSpec (propose ou apply), o plugin SHALL mostrar só as formas de chamar instaladas no projeto ou no nível do usuário (`~/.claude/`).

#### Scenario: Workflow entregue como skill
- **WHEN** o projeto tem a skill do workflow em `.claude/skills/` e não tem o comando em `.claude/commands/opsx/`
- **THEN** o plugin mostra a skill (por exemplo `/openspec-propose`) e não mostra `/opsx:propose`

#### Scenario: Workflow entregue como comando
- **WHEN** o projeto tem o comando do workflow em `.claude/commands/opsx/` e não tem a skill
- **THEN** o plugin mostra o comando (por exemplo `/opsx:apply`)

#### Scenario: As duas formas instaladas
- **WHEN** o projeto tem a skill e o comando do mesmo workflow
- **THEN** o plugin mostra as duas formas e diz que elas fazem a mesma coisa

#### Scenario: Forma instalada só no nível do usuário
- **WHEN** o projeto não tem a skill nem o comando e `~/.claude/` tem a skill do workflow
- **THEN** o plugin mostra a skill marcada como "instalada no nível do usuário"

#### Scenario: Triagem inicia o primeiro workflow
- **WHEN** o usuário escolhe o caminho `openspec` na triagem e o projeto tem só a skill do propose
- **THEN** a triagem inicia a skill do propose ou pede ao usuário que digite `/openspec-propose`, e não cita `/opsx:propose`

### Requirement: Avisar quando o workflow não está instalado
Quando nenhuma forma de chamar de um workflow está instalada, o plugin MUST dizer qual workflow falta e como instalá-lo, sem sugerir um comando inexistente.

#### Scenario: Workflow ausente
- **WHEN** a triagem recomenda o caminho `openspec` e não há nenhum arquivo do OpenSpec para o propose (com `propose` no nome) no projeto nem em `~/.claude/`
- **THEN** o próximo passo nomeia o workflow propose e indica rodar `openspec config profile`, ligar o workflow e depois rodar `openspec update` na raiz do projeto

### Requirement: Avisar quando os nomes instalados são desconhecidos
Quando os arquivos da tabela não existem, mas existem outros arquivos do OpenSpec para esse workflow (com o id do workflow no nome), o plugin MUST avisar que a referência pode estar desatualizada e MUST NOT sugerir reinstalar.

#### Scenario: OpenSpec renomeou uma skill
- **WHEN** o projeto tem `.claude/skills/openspec-apply/SKILL.md` e não tem nenhum arquivo da tabela para o apply, nem no projeto nem em `~/.claude/`
- **THEN** o plugin mostra o nome achado, diz que a referência não conhece esse nome e não sugere `openspec update`

### Requirement: Uma fonte para os nomes dos workflows
O plugin SHALL manter os nomes das skills e dos comandos dos workflows propose e apply do OpenSpec num único arquivo de referência. As skills do plugin e o README SHALL citar o workflow pelo nome e apontar para esse arquivo.

#### Scenario: Nenhum nome fixo fora da referência
- **WHEN** alguém procura `/opsx:`, `openspec-propose` e `openspec-apply-change` nos arquivos do plugin, fora de `references/openspec-workflows.md`
- **THEN** a busca não encontra nenhuma ocorrência

### Requirement: Indicar o archive depois do apply
Quando o plugin mostra o próximo passo de um caminho que inclui o workflow apply, o plugin SHALL mostrar o workflow archive logo depois do apply, na forma de chamar instalada.

#### Scenario: Caminho openspec com o archive instalado como skill
- **WHEN** a triagem recomenda o caminho `openspec` e o projeto tem a skill `openspec-archive-change`
- **THEN** o próximo passo termina com o apply seguido de `/openspec-archive-change <change>`

#### Scenario: Archive não instalado
- **WHEN** a triagem recomenda o caminho `openspec` e não há nenhum arquivo de skill ou comando do archive no projeto nem em `~/.claude/`
- **THEN** o próximo passo mostra o apply e, no lugar do archive, a mensagem de workflow não instalado

### Requirement: O review-tasks não oferece o archive
O `review-tasks` SHALL oferecer só o workflow apply no fim, porque o archive só faz sentido depois da implementação.

#### Scenario: Fim do review-tasks
- **WHEN** o `review-tasks` termina a resolução dos achados
- **THEN** a oferta final mostra o apply e não mostra o archive

### Requirement: Nome do archive na referência de workflows
O plugin SHALL manter os nomes da skill e do comando do archive no mesmo arquivo de referência que os de propose e apply.

#### Scenario: Nenhum nome fixo do archive fora da referência
- **WHEN** alguém procura `/opsx:archive` e `openspec-archive-change` em `skills`, `references`, `agents` e `README.md`, fora de `references/openspec-workflows.md`
- **THEN** a busca não encontra nenhuma ocorrência

### Requirement: Entregar ao usuário as skills do plugin
Quando o primeiro passo do caminho escolhido na triagem é uma skill deste plugin (por exemplo `/egm-openspec:explore`), a triagem MUST NOT chamá-la com a ferramenta `Skill` nem reproduzir o fluxo dela por outro meio. A triagem SHALL mostrar o comando pronto para o usuário digitar, com o pedido do usuário como argumento, e parar.

#### Scenario: Caminho full escolhido
- **WHEN** o usuário escolhe o caminho `full` na triagem
- **THEN** a triagem mostra `/egm-openspec:explore <pedido>` para o usuário digitar, não chama a ferramenta `Skill` e não inicia a exploração

#### Scenario: Caminho openspec escolhido
- **WHEN** o usuário escolhe o caminho `openspec` e o projeto tem a skill do propose
- **THEN** a triagem continua iniciando o propose como antes
