teste = int(input())

for contador in range(teste):
    texto1, texto2 = map(str, input().split())

    resultando = ""

    menor = min(len(texto1), len(texto2))

    for contador1 in range(menor):
        resultando += texto1[contador1]
        resultando += texto2[contador1]

    resultando += texto1[menor:]
    resultando += texto2[menor:]

    print(resultando)