# Soma dos números primos

N = int(input("Digite um numero: "))

Primos = 0
SomaPrimos = 0

for numero in range(1, N + 1):
    Quantidade = 0

    for divi in range(1, numero + 1):
        if numero % divi == 0:
            Quantidade += 1

    if Quantidade == 2:
        Primos += 1
        SomaPrimos += numero

print(f"Quantidade de numero primos: {Primos}")
print(f"A soma dos numeros primos: {SomaPrimos}")