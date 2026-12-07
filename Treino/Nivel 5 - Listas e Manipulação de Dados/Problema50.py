# Menor número da lista

Lista = []

for contador in range(5):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Menor = Lista[0]

for num in Lista:
    if num < Menor:
        Menor = num

print(f"O menor numero e: {Menor}")