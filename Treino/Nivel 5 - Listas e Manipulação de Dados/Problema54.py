# Separar números pares e ímpares

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Pares = []
Inpares = []

for num in Lista:
    if num % 2 == 0:
        Pares.append(num)
    else:
        Inpares.append(num)

print(f"Lista de numeros pares: {Pares}")
print(f"Lista de numero inpares: {Inpares}")