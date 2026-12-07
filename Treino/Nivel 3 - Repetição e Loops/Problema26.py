# Descobrir o maior número

Maior = 0

for contador in range(5):
    numero = int(input("Digite um numero: "))

    if numero > Maior:
        Maior = numero

print(f"O maior numero e: {Maior}")