teste = int(input())

for contador in range(1, teste + 1):

    comida = float(input())
    quantidade = 0

    while comida > 1:
        comida = comida / 2
        quantidade += 1
    
    print(f"{quantidade} dias")