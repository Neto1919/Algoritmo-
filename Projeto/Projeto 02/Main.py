from Mensal import listaExerciosMes
from Consultas import consultaDeTreinos, consultaDeDatas
from Cadastro import adicionarTreino, validarData
import json

def carregarDados():
    try:
        with open("Projeto/Projeto 02/Treinos.txt", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        return {}

def salvarDados(treinos):
    with open("Projeto/Projeto 02/Treinos.txt", "w", encoding="utf-8") as arquivo:
        json.dump(treinos, arquivo, indent=4, ensure_ascii=False)

treinos = carregarDados()

while True:
    print()
    print("========= Sistema de Academia =========")
    print("1 = Adicionar treino")
    print("2 = Listar treinos")
    print("3 = Exibir treinos por data")
    print("4 = Listar exercício no mês")
    print("0 = Sair")
    print()

    try:
        comando = int(input("Digite a opção: "))
    except ValueError:
        print("Digite apenas números!")
        continue

    print("=======================================")

    if comando == 1:
        print()
        treinos = adicionarTreino(treinos)
        salvarDados(treinos)
        print("=======================================")
    elif comando == 2:
        print()
        print(consultaDeTreinos(treinos))
        print("=======================================")
    elif comando == 3:
        print()
        data = input("Digite a data (DD/MM/AAAA): ")

        while not validarData(data):
            print("Data inválida! Digite novamente.")
            data = input("Digite a data (DD/MM/AAAA): ")

        print(consultaDeDatas(data, treinos))
        print("=======================================")
    elif comando == 4:
        resultado = listaExerciosMes(treinos)
        print()
        
        if isinstance(resultado, list):
            for exercicio in resultado:
                print(exercicio)
        else:
            print(resultado)

        print("=======================================")
    elif comando == 0:
        salvarDados(treinos)
        print("Você saiu do sistema!")
        break
    else:
        print("Esse comando não existe!")