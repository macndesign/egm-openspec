## ADDED Requirements

### Requirement: Entregar ao usuário as skills do plugin
Quando o primeiro passo do caminho escolhido na triagem é uma skill deste plugin (por exemplo `/egm-openspec:explore`), a triagem MUST NOT chamá-la com a ferramenta `Skill` nem reproduzir o fluxo dela por outro meio. A triagem SHALL mostrar o comando pronto para o usuário digitar, com o pedido do usuário como argumento, e parar.

#### Scenario: Caminho full escolhido
- **WHEN** o usuário escolhe o caminho `full` na triagem
- **THEN** a triagem mostra `/egm-openspec:explore <pedido>` para o usuário digitar, não chama a ferramenta `Skill` e não inicia a exploração

#### Scenario: Caminho openspec escolhido
- **WHEN** o usuário escolhe o caminho `openspec` e o projeto tem a skill do propose
- **THEN** a triagem continua iniciando o propose como antes
