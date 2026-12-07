# Contar pares até N

N = int(input("Digite um numero: "))

Quantidade = 0

for numero in range(2, N + 1, 2):
    Quantidade += 1

print(f"Quantidade de numeros pares: {Quantidade}")