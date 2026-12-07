def consultaDeTreinos(treinos):

    if len(treinos) == 0:
        return "Nenhum treino cadastrado!"

    lista = []

    for data in treinos:

        exercicios = len(treinos[data])

        lista.append(f"Data: {data}\nQuantidade de exercícios: {exercicios}")

    return "\n".join(lista)

def consultaDeDatas(data, treinos):

    if data not in treinos:
        return "Data sem cadastro."

    lista = []

    for exercicio in treinos[data]:

        lista.append("Exercício: " + exercicio["Exercicios"])
        lista.append("Repetições: " + str(exercicio["Repetições"]))
        lista.append("Séries: " + str(exercicio["Series"]))
        lista.append("-------------------------")

    return "\n".join(lista)