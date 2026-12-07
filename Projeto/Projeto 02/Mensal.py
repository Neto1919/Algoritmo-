def listaExerciosMes(treinos):

    print("####### Listar exercícios no mês #######")
    print()

    mes = input("Digite o mês: ")
    ano = input("Digite o ano: ")

    exerciciosMes = set()

    for verificar in treinos:

        mesData = verificar[3:5]
        anoData = verificar[6:10]

        if mesData == mes and anoData == ano:

            for exercicio in treinos[verificar]:
                nome = exercicio["Exercicios"]
                exerciciosMes.add(nome)

    if len(exerciciosMes) == 0:
        return "Nenhum exercício encontrado nesse mês!"
    
    return sorted(exerciciosMes)