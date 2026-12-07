# Média dos números pares

N = int(input("Digite um numero: "))

Soma = 0
Quantidade = 0

for numero in range(1, N + 1):
    if numero % 2 == 0:
        Soma += numero
        Quantidade += 1

if Quantidade == 0:
    print("Não e possivel fazer a media desse numero")
else:
    Media = Soma / Quantidade
    print(f"A media e: {Media}")

