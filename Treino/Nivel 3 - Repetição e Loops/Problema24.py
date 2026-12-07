# Soma + quantidade

N = int(input("Digite um numero: "))

Quantidade = 0
Soma = 0

for numero in range(1, N + 1):
    if numero % 3 == 0:
        Quantidade += 1
        Soma += numero

print(f"A quantidade de numeros divisiveis por 3: {Quantidade}")
print(f"A somas delas e: {Soma}")