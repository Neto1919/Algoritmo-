# Maior e menor número da lista

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Maior = Lista[0]
Menor = Lista[0]

for num in Lista:
    if Maior < num:
        Maior = num
        
    if Menor > num:
        Menor = num

print(f"O maior numero: {Maior}")
print(f"O menor numero: {Menor}")