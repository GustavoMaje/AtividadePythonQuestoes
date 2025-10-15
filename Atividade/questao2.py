"""
Módulo para a Questão 2 do trabalho M1.
"""

from typing import List, Tuple

from utils import exibir_resultado, ler_lista_numeros, validar_entrada_numerica


def encontrar_maior_menor(numeros: List[float]) -> Tuple[float, float]:
    """
    Encontra o maior e o menor número em uma lista.

    Args:
        numeros: Lista de números

    Returns:
        Tupla contendo o maior e o menor número da lista
    """
    return max(numeros), min(numeros)


def executar_questao2() -> None:
    """
    Executa a solução para a Questão 2: Encontrar maior e menor valor.
    """
    print("\n=== QUESTÃO 2 - MAIOR E MENOR VALOR ===")

    quantidade: int = int(validar_entrada_numerica("Quantos números deseja informar? "))
    numeros: List[float] = ler_lista_numeros("Digite o número", quantidade)

    maior: float
    menor: float
    maior, menor = encontrar_maior_menor(numeros)

    exibir_resultado("Resultado", f"Maior valor: {maior}\nMenor valor: {menor}")
