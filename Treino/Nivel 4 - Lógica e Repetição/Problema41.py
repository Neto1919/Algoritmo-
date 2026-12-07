# Soma dos divisores

N = int(input("Digite um numero: "))

Quantidade = 0
Soma = 0

for numero in range(1, N + 1):
    if N % numero == 0:
        Soma += numero
        Quantidade += 1
        print(f"Os divisores de {N}, são: {numero}")

print(f"A soma dos divisores: {Soma}")
print(f"Quantidade de divisores: {Quantidade}")