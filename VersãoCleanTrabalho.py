import math
from pysat.solvers import Glucose4
from pysat.formula import IDPool
from itertools import combinations, product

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
