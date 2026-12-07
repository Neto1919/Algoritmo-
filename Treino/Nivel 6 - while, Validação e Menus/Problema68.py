# Somar os números digitados até digitar 0

Contador = 1
Soma = 0

while Contador != 0:
    Numero = int(input("Digite um numero: "))
    Soma += Numero
    if Numero == 0:
        Contador = 0

print(Soma)