def ibge(pa, pb, g1, g2):
    anos = 0

    while pa <= pb:
        pa += int(pa * (g1 / 100))
        pb += int(pb * (g2 / 100))

        anos += 1

        if anos > 100:
            return "Mais de 1 seculo."

    return f"{anos} anos."

teste = int(input())

for contador in range(teste):
    pa, pb, g1, g2 = input().split()
    pa = int(pa)
    pb = int(pb)
    g1 = float(g1)
    g2 = float(g2)

    print(ibge(pa, pb, g1, g2))