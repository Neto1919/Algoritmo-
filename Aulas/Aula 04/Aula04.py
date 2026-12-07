N1 = int(input("Digite um numero: "))
N2 = int(input("Digite um numero: "))
N3 = int(input("Digite um numero: "))
N4 = int(input("Digite um numero: "))

Maior = N1

if N2 > Maior:
    Maior = N2
if N3 > Maior:
    Maior = N3
if N4 > Maior:
    Maior = N4

print(f"O maior numero: {Maior}")