# Spec Delta

## ADDED Requirements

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
