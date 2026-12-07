# Soma dos números da lista

Lista = []

Soma = 0

for contador in range(5):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

for num in Lista:
    Soma += num

print(f"Soma dos numeros: {Soma}")