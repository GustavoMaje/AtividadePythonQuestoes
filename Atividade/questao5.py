"""
Módulo para a Questão 5 do trabalho M1.
"""

from utils import exibir_resultado, validar_entrada_numerica


def converter_para_celsius(fahrenheit: float) -> float:
    """
    Converte temperatura de Fahrenheit para Celsius.

    Args:
        fahrenheit: Temperatura em graus Fahrenheit

    Returns:
        Temperatura convertida para graus Celsius
    """
    return (fahrenheit - 32) * 5 / 9


def converter_para_fahrenheit(celsius: float) -> float:
    """
    Converte temperatura de Celsius para Fahrenheit.

    Args:
        celsius: Temperatura em graus Celsius

    Returns:
        Temperatura convertida para graus Fahrenheit
    """
    return celsius * 9 / 5 + 32


def executar_questao5() -> None:
    """
    Executa a solução para a Questão 5: Conversão de temperatura.
    """
    print("\n=== QUESTÃO 5 - CONVERSÃO DE TEMPERATURA ===")

    print("Opções de conversão:")
    print("1. Celsius para Fahrenheit")
    print("2. Fahrenheit para Celsius")

    opcao = int(validar_entrada_numerica("Escolha uma opção (1 ou 2): "))

    if opcao == 1:
        temperatura = validar_entrada_numerica("Digite a temperatura em Celsius: ")
        resultado = converter_para_fahrenheit(temperatura)
        exibir_resultado(f"{temperatura}°C em Fahrenheit", f"{resultado:.2f}°F")
    elif opcao == 2:
        temperatura = validar_entrada_numerica("Digite a temperatura em Fahrenheit: ")
        resultado = converter_para_celsius(temperatura)
        exibir_resultado(f"{temperatura}°F em Celsius", f"{resultado:.2f}°C")
    else:
        print("Opção inválida!")
