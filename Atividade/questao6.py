"""
Módulo para a Questão 6 do trabalho M1.
"""

from typing import List

from utils import exibir_resultado, validar_entrada_numerica


def calcular_sequencia_fibonacci(n: int) -> List[int]:
    """
    Calcula os N primeiros números da sequência de Fibonacci.

    Args:
        n: Quantidade de números da sequência a serem calculados

    Returns:
        Lista contendo os N primeiros números da sequência de Fibonacci
    """
    fibonacci = [0, 1]

    if n <= 0:
        return []
    if n == 1:
        return [0]

    for i in range(2, n):
        fibonacci.append(fibonacci[i - 1] + fibonacci[i - 2])

    return fibonacci


def executar_questao6() -> None:
    """
    Executa a solução para a Questão 6: Sequência de Fibonacci.
    """
    print("\n=== QUESTÃO 6 - SEQUÊNCIA DE FIBONACCI ===")

    n = int(
        validar_entrada_numerica("Quantos elementos da sequência deseja calcular? ")
    )

    if n <= 0:
        print("O número deve ser positivo!")
        return

    sequencia = calcular_sequencia_fibonacci(n)

    exibir_resultado(f"{n} primeiros números da sequência de Fibonacci", sequencia)
