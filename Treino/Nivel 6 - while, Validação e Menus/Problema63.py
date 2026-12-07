# Somar números até N

Numero = int(input("Digite um numero: "))

Contador = 1
Soma = 0

while Contador <= Numero:
    Soma += Contador
    Contador += 1

print(f"Soma: {Soma}")