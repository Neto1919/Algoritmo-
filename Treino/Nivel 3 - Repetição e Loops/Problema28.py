# Maior e menor

Menor = 0
Maior = 0

for contador in range(5):
    numero = int(input("Digite um numero: "))

    if contador == 0:
        Menor = numero
        Maior = numero
    else:
        if numero < Menor:
            Menor = numero

        if numero > Maior:
            Maior = numero

print(f"O maior numero e: {Maior}")
print(f"O menor numero e: {Menor}")