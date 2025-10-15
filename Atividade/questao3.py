"""
Módulo para a Questão 3 do trabalho M1.
"""

from utils import exibir_resultado, validar_entrada_numerica


def calcular_fatorial(numero: int) -> int:
    """
    Calcula o fatorial de um número inteiro não-negativo.

    Args:
        numero: Número inteiro não-negativo

    Returns:
        Fatorial do número
    """
    if numero < 0:
        raise ValueError("O fatorial não está definido para números negativos")

    resultado: int = 1
    for i in range(2, numero + 1):
        resultado *= i

    return resultado


def executar_questao3() -> None:
    """
    Executa a solução para a Questão 3: Cálculo de fatorial.
    """
    print("\n=== QUESTÃO 3 - CÁLCULO DE FATORIAL ===")

    while True:
        numero: int = int(
            validar_entrada_numerica("Digite um número inteiro não-negativo: ")
        )
        if numero >= 0:
            break
        print("O número deve ser não-negativo!")

    fatorial: int = calcular_fatorial(numero)

    exibir_resultado(f"Fatorial de {numero}", fatorial)
