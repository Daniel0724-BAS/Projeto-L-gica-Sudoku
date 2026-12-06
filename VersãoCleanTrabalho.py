import math
from pysat.solvers import Glucose4
from pysat.formula import IDPool
from itertools import combinations, product

## Informações do trabalho no README

sudoku = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

def dimensoes_bloco(tamanho):
    for a in range(math.isqrt(tamanho), 0, -1):
        # Pega o menor divisor de tamanho.
        if tamanho % a == 0:
            l = tamanho // a
            return a, l # Retorna as dimensões do bloco no formato (altura, largura)
    return None

def resolver_sudoku(sudoku):
    tamanho_linha = len(sudoku)

    # Verifica se todas as linhas do sudoku tem o mesmo tamanho.
    if tamanho_linha < 4 or any(len(linha) != tamanho_linha for linha in sudoku):
        raise ValueError("O tabuleiro do Sudoku deve ser uma matriz quadrada N x N (tamanho_linha >= 4).")

    bloco_linhas, bloco_colunas = dimensoes_bloco(tamanho_linha)

        # Verifica se é primo
    if bloco_linhas == 1:
        raise ValueError(f"{tamanho_linha} é número primo e não forma quadrantes válidos no tabuleiro do Sudoku.")

    vpool = IDPool() # Instância utilizada no código inteiro
    formula = Glucose4() # Solver

    # Simplifica a escrita do código
    def var(l, c, val):
        return vpool.id((l, c, val))

    # Garante que tenha um número de 1 até N por casa do quadrante.
    for l, c in product(range(tamanho_linha), repeat=2):
        casas = [var(l, c, val) for val in range(1, tamanho_linha + 1)]
        formula.add_clause(casas)
        for x1, x2 in combinations(casas, 2):
            formula.add_clause([-x1, -x2])

    # Verifica repetição em linhas e colunas.
    for idx, val in product(range(tamanho_linha), range(1, tamanho_linha + 1)):
        # Garante unicidade de valores em colunas.
        for c1, c2 in combinations(range(tamanho_linha), 2):
            formula.add_clause([-var(idx, c1, val), -var(idx, c2, val)])
        # Garante unicidade de valores em linhas.
        for l1, l2 in combinations(range(tamanho_linha), 2):
            formula.add_clause([-var(l1, idx, val), -var(l2, idx, val)])

    # Garante a unicidade dos valores por quadrante.
    for ql in range(0, tamanho_linha, bloco_linhas):
        for qc in range(0, tamanho_linha, bloco_colunas):
            # Extrai endereço (l, c) de cada casa no quadrante.
            bloco = list(product(range(ql, ql + bloco_linhas), range(qc, qc + bloco_colunas)))
            for val in range(1, tamanho_linha + 1):
                for (l1, c1), (l2, c2) in combinations(bloco, 2):
                    formula.add_clause([-var(l1, c1, val), -var(l2, c2, val)])

    # Adiciona os valores pré-estabelecidos no sudoku (que não sejam 0).
    for l, c in product(range(tamanho_linha), repeat=2):
        val = sudoku[l][c]
        if val != 0:
            # Verificia se o valor de alguma casa no bloco é maior que o tamanho da linha.
            if not (1 <= val <= tamanho_linha):
                raise ValueError(f"Valor inválido {val} em ({l}, {c}).")

            formula.add_clause([var(l, c, val)])

    # Resolve o tabuleiro do Sudoku levando em conta a formula lógica criada.
    if not formula.solve():
        return None

    solucao = [[0] * tamanho_linha for _ in range(tamanho_linha)]

    for casa in formula.get_model():
        if casa > 0:
            l, c, val = vpool.obj(casa)
            solucao[l][c] = val

    return solucao

def imprimir_sudoku(grid):
    tamanho_linha = len(grid)
    bloco_linhas, bloco_colunas = dimensoes_bloco(tamanho_linha)
    largura = len(str(tamanho_linha))
    num_divisores_vert = (tamanho_linha // bloco_colunas) - 1

    for l in range(tamanho_linha):
        if l % bloco_linhas == 0 and l != 0:
            print("-" * (tamanho_linha * (largura + 1) + num_divisores_vert * 2 - 1))
        linha = []
        for c in range(tamanho_linha):
            if c % bloco_colunas == 0 and c != 0:
                linha.append("|")
            val = str(grid[l][c]) if grid[l][c] != 0 else "."
            linha.append(val.rjust(largura))
        print(" ".join(linha))

solucao = resolver_sudoku(sudoku)

if solucao is None:
    print("Nenhuma solução encontrada.")
else:
    print("Solução encontrada:")
    imprimir_sudoku(solucao)

