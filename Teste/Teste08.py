N1 = int(input("Digite um numero: "))
N2 = int(input("Digite um numero: "))
N3 = int(input("Digite um numero: "))

Maior = N1 

if N1 == N2 == N3:
    print("Os trés são iguais")
elif N1 == N2 or N2 == N3 or N1 == N3:
    print("Dois numeros iguais")
else:
    print("Os trés são diferentes")

if N2 > Maior:
    Maior = N2
elif N3 > Maior:
    Maior = N3

print(f"O  maior numero {Maior}")