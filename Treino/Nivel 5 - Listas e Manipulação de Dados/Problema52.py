# Soma dos números pares

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

QuantidadePares = 0
SomaPares = 0

for num in Lista:
    if num % 2 == 0:
        QuantidadePares += 1
        SomaPares += num

print(f"Quantidade de numero pares: {QuantidadePares}")
print(f"A soma dos numeros pares: {SomaPares}")