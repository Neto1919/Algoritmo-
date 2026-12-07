# Contando números pares

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

QuantidadePares = 0

for num in Lista:
    if num % 2 == 0:
        QuantidadePares += 1

print(f"Existe {QuantidadePares} numeros pares na lista.")