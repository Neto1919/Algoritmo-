from datetime import datetime

def validarData(data):
    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True
    except ValueError:
        return False

def solicitarData():

    data = input("Digite a data (DD/MM/AAAA): ")

    while not validarData(data):
        print("Data inválida! Digite novamente.")
        data = input("Digite a data (DD/MM/AAAA): ")

    return data

def solicitarExercicio():

    nomeExercicio = input("Digite o nome do exercício: ").strip()

    while nomeExercicio == "":
        print("O nome do exercício não pode ficar vazio!")
        nomeExercicio = input("Digite o nome do exercício: ").strip()

    return nomeExercicio

def validarNumero(mensagem):

    numero = input(mensagem)

    while not numero.isdigit() or int(numero) <= 0:
        print("Digite um número inteiro maior que zero!")
        numero = input(mensagem)

    return int(numero)

def continuarCadastro():

    print()
    saida = (input("Você deseija adicionar outro treino ? \n Digite: \n (1): Continua \n (0): Sair \n Digite: "))

    while saida not in ["0", "1"]:
        print("Digite apenas 0 ou 1!")
        saida = input("Digite: ").strip()

    return saida == "1"

def adicionarTreino(treinos):

    while True:

        data = solicitarData()

        if data not in treinos:
            treinos[data] = []

        nomeExercicio = solicitarExercicio()

        repeticoes = validarNumero("Quantas repetições: ")

        series = validarNumero("Quantas séries: ")

        treinos[data].append({
            "Exercicios": nomeExercicio,
            "Repetições": repeticoes,
            "Series": series
        })

        print("Treino cadastrado com sucesso!")

        if not continuarCadastro():
            break

    return treinos