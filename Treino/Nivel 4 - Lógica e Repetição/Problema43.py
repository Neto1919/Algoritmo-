# Número primo

N = int(input("Digite um numero: "))

Quantidade = 0

for numero in range(1, N + 1):
    if N % numero == 0:
        Quantidade += 1

if Quantidade == 2:
    print(f"Esse numero {N} e primo")
elif N == 1:
    print(f"Esse numero {N} não e primo")
else:
    print(f"Esse numero {N} não e primo")
