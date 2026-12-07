N1 = int(input("Digite um numero: "))
N2 = int(input("Digite um numero: "))
N3 = int(input("Digite um numero: "))

Menor = N1

if N2 < Menor:
    Menor = N2
elif N3 < Menor:
    Menor = N3

print(f"O menor numero: {Menor}")