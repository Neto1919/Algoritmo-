# Maior número da lista

Lista = []

for contador in range(5):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Maior = Lista[0]

for num in Lista:
    if num > Maior: 
        Maior = num

print(f"O maior numero da lista e: {Maior}")