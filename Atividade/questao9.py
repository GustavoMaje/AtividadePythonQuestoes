"""
Módulo para a Questão 9 do trabalho M1.
"""

from typing import Dict

from utils import exibir_resultado


def contar_vogais_consoantes(texto: str) -> Dict[str, int]:
    """
    Conta o número de vogais e consoantes em um texto.

    Args:
        texto: Texto a ser analisado

    Returns:
        Dicionário com a contagem de vogais e consoantes
    """
    vogais = 0
    consoantes = 0

    for caractere in texto.lower():
        if caractere in "aeiouáàâãéèêíìîóòôõúùû":
            vogais += 1
        elif caractere.isalpha():
            consoantes += 1

    return {"vogais": vogais, "consoantes": consoantes}


def executar_questao9() -> None:
    """
    Executa a solução para a Questão 9: Contagem de vogais e consoantes.
    """
    print("\n=== QUESTÃO 9 - CONTAGEM DE VOGAIS E CONSOANTES ===")

    texto = input("Digite um texto: ")

    contagem = contar_vogais_consoantes(texto)

    exibir_resultado(
        "Análise do texto",
        f"Vogais: {contagem['vogais']}\nConsoantes: {contagem['consoantes']}",
    )
