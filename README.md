# Projeto-L-gica-Sudoku

# Projeto: Lógica Sudoku

## O que utilizamos no trabalho?

Utilizamos a função `IDPool()` da biblioteca PySAT.

### IDPool()

Ela funciona como uma tabela que traduz símbolos para números inteiros ou números inteiros para símbolos, dependendo da função utilizada.

**Funções utilizadas no código:**

- **`IDPool.id(simbolo)`**: gera um ID sequencial para o símbolo, ou seja, um número inteiro.

  Equivalente a:
  - `mapping_to_int = {}`
  - `counter_mapping = 1`

  **OBS.:** Ao traduzir pela primeira vez um valor, o ID associado a ele não pode ser alterado (a não ser que a instância seja reiniciada ou chegue ao fim).

- **`IDPool.obj(ID)`**: retorna o símbolo associado àquele ID.

  Equivalente a:
  - `mapping_from_int = {}`

### Funções da biblioteca itertools

Para deixar o código mais legível e simplificar a verificação de várias combinações, utilizamos as funções `product()` e `combinations()` da biblioteca `itertools`.

- **`product()`**: gera um produto cartesiano. É utilizado para evitar vários laços `for` aninhados.

- **`combinations()`**: gera combinações únicas e não leva em conta a ordem dos elementos.