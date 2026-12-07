# Quantos números primos existem?

N = int(input("Digite um numero: "))

primos = 0

for numero in range(1, N + 1):
    Quantidade = 0

    for divi in range(1, numero + 1):
        if numero % divi == 0:
            Quantidade += 1

    if Quantidade == 2:
        primos += 1

print(f"Quantidade de numero primos: {primos}")