# Estatísticas de 5 números

Maior = 0
Menor = 0
Soma = 0

for contador in range(5):
    numero = int(input("Digite um numero: "))

    if contador == 0:
        Maior = numero
        Menor = numero

    if numero > Maior:
        Maior = numero

    if numero < Menor:
        Menor = numero

    Soma += numero

Media = Soma / 5

print(f"A soma dos numero e: {Soma}")
print(f"A media dos numeros e: {Media}")
print(f"O maior numero e: {Maior}")
print(f"O menor numero e: {Menor}")