# Pares e ímpares

QuantidadePares = 0
QuantidadeImpares = 0
SomaPares = 0
SomaImpares = 0

for contador in range(10):
    numero = int(input("Digite um numero: "))

    if numero % 2 == 0:
        SomaPares += numero
        QuantidadePares += 1
    else:
        SomaImpares += numero
        QuantidadeImpares += 1

print(f"A soma dos numero pares: {SomaPares}")
print(f"A quantidade de numero pares: {QuantidadePares}")
print(f"A soma dos numeros impares: {SomaImpares}")
print(f"A quantidade de numero impares: {QuantidadeImpares}")