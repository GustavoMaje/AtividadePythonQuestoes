"""
Questão 1: Calcular média de notas e ver se o aluno foi aprovado.
"""

# Importamos as funções que vamos usar
from utils import exibir_resultado, validar_entrada_numerica


def calcular_media(nota1: float, nota2: float, nota3: float) -> float:
    """
    Calcula a média de três notas somando e dividindo por 3.

    Args:
        nota1: Primeira nota
        nota2: Segunda nota
        nota3: Terceira nota

    Returns:
        A média das três notas
    """
    # Soma as notas e divide por 3
    return (nota1 + nota2 + nota3) / 3


def verificar_aprovacao(media: float) -> str:
    """
    Verifica se o aluno passou ou não.

    Args:
        media: A média do aluno

    Returns:
        "Aprovado" se a média for 7 ou mais, "Reprovado" caso contrário
    """
    # Se a média for maior ou igual a 7, retorna "Aprovado"
    if media >= 7.0:
        return "Aprovado"
    # Senão, retorna "Reprovado"
    else:
        return "Reprovado"


def executar_questao1() -> None:
    """
    Executa todo o programa da questão 1.
    """
    # Mostra o título da questão
    print("\n=== QUESTÃO 1 - CÁLCULO DE MÉDIA ===")

    # Pede as três notas para o usuário
    nota1: float = validar_entrada_numerica("Digite a primeira nota: ")
    nota2: float = validar_entrada_numerica("Digite a segunda nota: ")
    nota3: float = validar_entrada_numerica("Digite a terceira nota: ")

    # Calcula a média
    media: float = calcular_media(nota1, nota2, nota3)

    # Verifica se o aluno foi aprovado
    situacao: str = verificar_aprovacao(media)

    # Mostra o resultado
    exibir_resultado(f"Média: {media:.2f}", situacao)
