def resultador(texto1, texto2):
    novo = ""

    menor = min(len(texto1), len(texto2))

    for contador in range(menor):
        novo += texto1[contador]
        novo += texto2[contador]

    novo += texto1[menor:]
    novo += texto2[menor:]

    return novo

teste = int(input())

for leitor in range(teste):
    nome1, nome2 = map(str, input().split())

    print(resultador(nome1, nome2))