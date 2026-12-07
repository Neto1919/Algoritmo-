entrada = int(input())

coelho = 0
sapo = 0
rato = 0

for contador in range(1, entrada + 1):
    quantia, tipo = input().split()

    quantia = int(quantia)
    tipo = str(tipo)

    if tipo == "C":
        coelho += quantia
    elif tipo == "R":
        rato += quantia
    elif tipo == "S":
        sapo += quantia

total = coelho + sapo + rato

percen1 = (coelho / total) * 100
percen2 = (rato / total) * 100
percen3 = (sapo / total) * 100

print(f"TOTAL: {total} cobaias")
print(f"TOTAL de coelhos: {coelho}")
print(f"TOTAL de ratos: {rato}")
print(f"TOTAL de sapos: {sapo}")
print(f"Percentual de coelhos: {percen1:.2f} %")
print(f"Percentual de ratos: {percen2:.2f} %")
print(f"Percentual de sapos: {percen3:.2f} %")