# Soma dos pares até N

N = int(input("Digite um numero: "))

SomaPares = 0

for numero in range(1, N + 1):
    if numero % 2 == 0:
        SomaPares += numero

print(f"A soma dos numeros pares: {SomaPares}")