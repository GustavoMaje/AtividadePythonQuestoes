"""
Programa principal - Executa todas as questões do trabalho.
"""

# Importa a biblioteca do sistema operacional (para limpar a tela)
import os

# Importa as funções que executam cada questão
from questao1 import executar_questao1
from questao2 import executar_questao2
from questao3 import executar_questao3
from questao4 import executar_questao4
from questao5 import executar_questao5
from questao6 import executar_questao6
from questao7 import executar_questao7
from questao8 import executar_questao8
from questao9 import executar_questao9
from questao10 import executar_questao10


def limpar_tela() -> None:
    """
    Limpa a tela do terminal para deixar mais organizado.
    """
    # Verifica o sistema operacional e usa o comando adequado
    os.system("cls" if os.name == "nt" else "clear")


def exibir_menu() -> None:
    """
    Mostra as opções do menu principal.
    """
    # Mostra cabeçalho
    print("=" * 40)
    print("TRABALHO M1 - PROGRAMAÇÃO")
    print("=" * 40)

    # Mostra as opções
    print("1. Questão 1 - Cálculo de média")
    print("2. Questão 2 - Maior e menor valor")
    print("3. Questão 3 - Cálculo de fatorial")
    print("4. Questão 4 - Verificação de número primo")
    print("5. Questão 5 - Conversão de temperatura")
    print("6. Questão 6 - Sequência de Fibonacci")
    print("7. Questão 7 - Verificação de palíndromo")
    print("8. Questão 8 - Cálculo de IMC")
    print("9. Questão 9 - Contagem de vogais e consoantes")
    print("10. Questão 10 - Ordenação de lista")
    print("0. Sair")

    # Linha de separação
    print("=" * 40)


def main() -> None:
    """
    Função principal que inicia o programa.
    """
    # Loop principal - fica executando até o usuário escolher sair
    while True:
        # Limpa a tela para ficar mais organizado
        limpar_tela()

        # Mostra o menu de opções
        exibir_menu()

        # Tenta ler a opção do usuário
        try:
            opcao: int = int(input("Escolha uma opção: "))
        except ValueError:
            # Se o usuário não digitar um número
            print("Opção inválida! Pressione Enter para continuar...")
            input()
            continue  # Volta para o início do loop

        # Executa a opção escolhida
        if opcao == 0:
            print("Saindo do programa. Até mais!")
            break  # Sai do loop e termina o programa
        elif opcao == 1:
            executar_questao1()
        elif opcao == 2:
            executar_questao2()
        elif opcao == 3:
            executar_questao3()
        elif opcao == 4:
            executar_questao4()
        elif opcao == 5:
            executar_questao5()
        elif opcao == 6:
            executar_questao6()
        elif opcao == 7:
            executar_questao7()
        elif opcao == 8:
            executar_questao8()
        elif opcao == 9:
            executar_questao9()
        elif opcao == 10:
            executar_questao10()
        else:
            print("Opção inválida!")

        # Aguarda o usuário pressionar Enter antes de voltar ao menu
        input("\nPressione Enter para voltar ao menu principal...")


# Esse if verifica se este arquivo está sendo executado diretamente
if __name__ == "__main__":
    main()  # Se estiver, executa a função main()
