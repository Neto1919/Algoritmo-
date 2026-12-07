def cesta(comida, dias):

    if comida < 1:
        return f"{dias} dias"
    else:
        comida = comida / 2
        dias += 1

    return cesta(comida, dias)
    
dias = 0

teste = int(input())

for contador in range(teste):
    lache = float(input())
    print(cesta(lache, dias))