# Quantidade e soma

N = int(input("Digite um numero: "))

Soma = 0
Quantidade = 0

for pares in range(1, N + 1):
    if pares % 2 == 0:
        Soma += pares
        Quantidade += 1

print(f"A soma dos numeros pares: {Soma}")
print(f"Quantidade de numeros pares: {Quantidade}")