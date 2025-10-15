"""
Questão 7: Verificar se uma palavra ou frase é um palíndromo.
Um palíndromo é algo que se lê igual de trás para frente.
"""

from utils import exibir_resultado


def verificar_palindromo(texto: str) -> bool:
    """
    Verifica se um texto é igual lido de trás para frente.

    Args:
        texto: O texto para verificar

    Returns:
        True se for um palíndromo, False se não for
    """
    # Remove espaços e deixa tudo minúsculo para comparar
    texto_formatado: str = texto.lower().replace(" ", "")

    # Verifica se o texto é igual ao inverso dele mesmo
    # [::-1] inverte o texto (do último caractere até o primeiro)
    return texto_formatado == texto_formatado[::-1]


def executar_questao7() -> None:
    """
    Executa o programa da questão 7.
    """
    # Mostra o título da questão
    print("\n=== QUESTÃO 7 - VERIFICAÇÃO DE PALÍNDROMO ===")

    # Pede um texto para o usuário
    texto: str = input("Digite uma palavra ou frase: ")

    # Verifica se é um palíndromo
    if verificar_palindromo(texto):
        resultado: str = "É um palíndromo"
    else:
        resultado = "Não é um palíndromo"

    # Mostra o resultado
    exibir_resultado(f"'{texto}'", resultado)
