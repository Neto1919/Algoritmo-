# Média dos pares e dos ímpares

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

if QuantidadePares == 0:
    print("Não e possivel fazer a media dos numero Pares")
else:
    MediaPares = SomaPares / QuantidadePares
    print(f"A media dos numeros pares: {MediaPares}")

if QuantidadeImpares == 0:
    print("Não e possivel fazer a media dos numeros impares")
else:
    MediaImpares = SomaImpares / QuantidadeImpares
    print(f"A media dos numeros impares: {MediaImpares}")

print(f"A soma dos numero pares: {SomaPares}")
print(f"Quantidade de numeros pares: {QuantidadePares}")
print(f"A soma dos numeros impares: {SomaImpares}")
print(f"Quantidade de numeros impares: {QuantidadeImpares}")