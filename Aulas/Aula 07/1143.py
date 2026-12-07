n = int(input())

quadrado = 0
cubo = 0

for contador in range(1, n + 1):
    t1 = contador ** 2
    t2 = contador ** 3
    print(f"{contador} {t1} {t2}")