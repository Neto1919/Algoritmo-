def cesta(comida):
    dias = 0

    while comida > 1:
        comida = comida / 2
        dias += 1

    return f"{dias} dias"

teste = int(input())

for contador in range(teste):
    lache = float(input())
    print(cesta(lache))