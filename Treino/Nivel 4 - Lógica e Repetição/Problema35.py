# Soma dos números até N

N = int(input("Digite um numero: "))

Soma = 0

for somador in range(1, N + 1):
    Soma += somador

print(f"A soma dos numero foi: {Soma}")