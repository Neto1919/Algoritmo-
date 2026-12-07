# Contar números pares até N

Numero = int(input("Digite um numero: "))

Quantidade = 0
Contador = 1

while Contador <= Numero:
    if Contador % 2 == 0:
        Quantidade += 1
        Contador += 1
    else:
        Contador += 1

print(f"Quantidade de numero pares: {Quantidade}")