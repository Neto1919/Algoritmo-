# Soma dos números divisíveis por 3

N = int(input("Digite um numero: "))

Soma = 0

for numero in range(1, N + 1):
    if numero % 3 == 0:
        Soma += numero

print(f"A soma foi de: {Soma}")