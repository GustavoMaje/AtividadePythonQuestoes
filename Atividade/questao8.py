"""
Módulo para a Questão 8 do trabalho M1.
"""

from utils import exibir_resultado, validar_entrada_numerica


def calcular_imc(peso: float, altura: float) -> float:
    """
    Calcula o Índice de Massa Corporal (IMC).

    Args:
        peso: Peso em kg
        altura: Altura em metros

    Returns:
        Valor do IMC
    """
    return peso / (altura**2)


def classificar_imc(imc: float) -> str:
    """
    Classifica o IMC de acordo com a tabela padrão.

    Args:
        imc: Valor do IMC

    Returns:
        Classificação do IMC
    """
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidade grau 1"
    elif imc < 40:
        return "Obesidade grau 2"
    else:
        return "Obesidade grau 3"


def executar_questao8() -> None:
    """
    Executa a solução para a Questão 8: Cálculo de IMC.
    """
    print("\n=== QUESTÃO 8 - CÁLCULO DE IMC ===")

    peso = validar_entrada_numerica("Digite seu peso (kg): ")
    altura = validar_entrada_numerica("Digite sua altura (m): ")

    if peso <= 0 or altura <= 0:
        print("Valores inválidos! Peso e altura devem ser positivos.")
        return

    imc = calcular_imc(peso, altura)
    classificacao = classificar_imc(imc)

    exibir_resultado(
        "Resultado do IMC", f"IMC: {imc:.2f}\nClassificação: {classificacao}"
    )
