# Positivos, negativos e zeros

QuantidadePositivos = 0
QuantidadeNegativos = 0
QuantidadeZeros = 0
SomaPositivos = 0
SomaNegativos = 0

for contador in range(10):
    numero = int(input("Digite um numero: "))

    if numero == 0:
        QuantidadeZeros += 1

    if numero > 0:
        SomaPositivos += numero
        QuantidadePositivos += 1

    if numero < 0:
        SomaNegativos += numero
        QuantidadeNegativos += 1

print(f"A soma dos numeros positivos: {SomaPositivos}")
print(f"A soma dos numeros negativos: {SomaNegativos}")
print(f"Quantidade de numeros positivos: {QuantidadePositivos}")
print(f"Quantidade de numeros negativos: {QuantidadeNegativos}")
print(f"Quantidade de numeros zeros: {QuantidadeZeros}")