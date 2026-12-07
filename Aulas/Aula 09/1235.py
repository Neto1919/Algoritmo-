teste = int(input())

for contador in range(teste):
    texto = input()

    olhando = len(texto) // 2

    esquerda = texto[:olhando]
    direita = texto[olhando:]

    esquerda = esquerda[::-1]
    direita = direita[::-1]

    print(esquerda + direita)