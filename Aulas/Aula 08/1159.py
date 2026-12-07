numero = int(input())

soma = 0
quantidade = 0

while numero != 0:
    for contador in range(numero, 10000):
        if contador % 2 == 0:
            soma += contador
            quantidade += 1
        elif quantidade == 5:
            print(soma)
            break

    soma = 0
    quantidade = 0
    numero = int(input())