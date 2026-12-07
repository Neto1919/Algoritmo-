# Menor número

Menor = 0

for contador in range(5):
    numero = int(input("Digite um numero: "))

    if contador == 0:
        Menor = numero
    elif numero < Menor:
        Menor = numero
    
print(f"O menor numero e: {Menor}")