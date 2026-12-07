# Divisores de um número

N = int(input("Digite um numero: "))

Quantidade = 0

for numero in range(1, N + 1):
    if N % numero == 0:
        print(f"Divisores de {N} são {numero}")
        Quantidade += 1

print(f"A quantidade de divisores: {Quantidade}")