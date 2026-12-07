# Média dos divisores

N = int(input("Digite um numero: "))

Quantidade = 0
Soma = 0

for numero in range(1, N + 1):
    if N % numero == 0:
        Soma += numero
        Quantidade += 1
        print(f"Os divisores de {N}, são: {numero}")

if Quantidade == 0:
    print("Não e possivel fazer a media")
else:
    Media = Soma / Quantidade
    print(f"A media dos divisores: {Media}")

print(f"A soma dos divisores: {Soma}")
print(f"Quantidade dos divisores: {Quantidade}")