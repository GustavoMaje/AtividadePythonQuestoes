"""
Módulo para a Questão 10 do trabalho M1.
"""

from typing import List

from utils import exibir_resultado, ler_lista_numeros, validar_entrada_numerica


def ordenar_lista(numeros: List[float], crescente: bool = True) -> List[float]:
    """
    Ordena uma lista de números.

    Args:
        numeros: Lista de números a ser ordenada
        crescente: True para ordenação crescente, False para decrescente

    Returns:
        Lista ordenada conforme especificado
    """
    return sorted(numeros) if crescente else sorted(numeros, reverse=True)


def executar_questao10() -> None:
    """
    Executa a solução para a Questão 10: Ordenação de lista.
    """
    print("\n=== QUESTÃO 10 - ORDENAÇÃO DE LISTA ===")

    quantidade = int(validar_entrada_numerica("Quantos números deseja ordenar? "))
    numeros = ler_lista_numeros("Digite o número", quantidade)

    print("\nTipo de ordenação:")
    print("1. Crescente")
    print("2. Decrescente")

    opcao = int(validar_entrada_numerica("Escolha uma opção (1 ou 2): "))

    if opcao == 1:
        resultado = ordenar_lista(numeros, True)
        tipo = "crescente"
    elif opcao == 2:
        resultado = ordenar_lista(numeros, False)
        tipo = "decrescente"
    else:
        print("Opção inválida!")
        return

    exibir_resultado(f"Lista ordenada ({tipo})", resultado)
