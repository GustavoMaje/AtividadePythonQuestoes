"""
Módulo para a Questão 4 do trabalho M1.
"""

from utils import exibir_resultado, validar_entrada_numerica


def verificar_primo(numero: int) -> bool:
    """
    Verifica se um número é primo.

    Args:
        numero: Número inteiro a ser verificado

    Returns:
        True se o número é primo, False caso contrário
    """
    if numero <= 1:
        return False

    if numero <= 3:
        return True

    if numero % 2 == 0 or numero % 3 == 0:
        return False

    i: int = 5
    while i * i <= numero:
        if numero % i == 0 or numero % (i + 2) == 0:
            return False
        i += 6

    return True


def executar_questao4() -> None:
    """
    Executa a solução para a Questão 4: Verificação de número primo.
    """
    print("\n=== QUESTÃO 4 - VERIFICAÇÃO DE NÚMERO PRIMO ===")

    numero: int = int(validar_entrada_numerica("Digite um número inteiro positivo: "))

    resultado: str = "É primo" if verificar_primo(numero) else "Não é primo"

    exibir_resultado(f"O número {numero}", resultado)
