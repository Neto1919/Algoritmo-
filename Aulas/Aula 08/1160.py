casos = int(input())

for contador in range(casos):
    PA, PB, G1, G2 = map(float, input().split())

    quantidade = 0

    while PA <= PB and quantidade <= 100:
        PA = int(PA + (PA * G1) / 100)
        PB = int(PB + (PB * G2) / 100)
        quantidade += 1

    if quantidade > 100:
        print("Mais de 1 seculo.")
    else:
        print(f"{quantidade} anos.")