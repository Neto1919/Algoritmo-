# Contar números divisíveis por 3

N = int(input("Digite um numero: "))

Quantidade = 0

for numero in range(1, N + 1):
    if numero % 3 == 0:
        Quantidade += 1

print(f"A quantidade de numeros divisiveis por 3 e: {Quantidade}")