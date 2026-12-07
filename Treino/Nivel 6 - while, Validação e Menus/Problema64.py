# Somar apenas números pares até N

Numero = int(input("Digite um numero: "))

Contador = 1
Soma = 0

while Contador <= Numero:
    if Contador % 2 == 0:
        Soma += Contador
        Contador += 1
    else:
        Contador += 1

print(f"Soma: {Soma}")