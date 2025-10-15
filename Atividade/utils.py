"""
Funções úteis que serão usadas em várias questões.
"""

from typing import Any, List  # tipos para as funções


def validar_entrada_numerica(mensagem: str) -> float:
    """
    Pede um número ao usuário e verifica se é válido.

    Args:
        mensagem: O texto que aparece para o usuário

    Returns:
        O número que o usuário digitou
    """
    # Fica repetindo até o usuário digitar um número válido
    while True:
        try:
            # Tenta converter o que o usuário digitou para um número
            return float(input(mensagem))
        except ValueError:
            # Se não conseguir, mostra essa mensagem e tenta de novo
            print("Ops! Isso não é um número. Tente novamente.")


def ler_lista_numeros(mensagem: str, quantidade: int) -> List[float]:
    """
    Lê vários números, um por um.

    Args:
        mensagem: O texto mostrado ao pedir cada número
        quantidade: Quantos números serão pedidos

    Returns:
        Uma lista com todos os números
    """
    # Cria uma lista vazia para guardar os números
    numeros: List[float] = []

    # Pede cada número, um por um
    for i in range(quantidade):
        numeros.append(validar_entrada_numerica(f"{mensagem} {i + 1}: "))

    return numeros


def exibir_resultado(titulo: str, resultado: Any) -> None:
    """
    Mostra o resultado na tela de um jeito bonito.

    Args:
        titulo: O título do resultado
        resultado: O que será mostrado
    """
    # Desenha uma linha de separação
    print(f"\n{'-' * 30}")
    # Mostra o título
    print(f"{titulo}:")
    # Mostra o resultado
    print(f"{resultado}")
    # Desenha outra linha de separação
    print(f"{'-' * 30}\n")
