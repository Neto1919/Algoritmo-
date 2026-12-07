N1 = int(input("Digite um numero: "))
N2 = int(input("Digite um numero: "))
N3 = int(input("Digite um numero: "))

Maior = N1

if N2 > Maior:
    Maior = N2
elif N3 > Maior:
    Maior = N3

print(f"O maior numero: {Maior}")