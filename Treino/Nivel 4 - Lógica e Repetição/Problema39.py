# Média dos divisíveis por 3

N = int(input("Digite um numero: "))

Soma = 0
Quantidade = 0

for numero in range(1, N + 1):
    if numero % 3 == 0:
        Soma += numero
        Quantidade += 1

if Quantidade == 0:
    print("Não e possivel fazer a media")
else:
    Media = Soma / Quantidade
    print(f"A media dos numeros: {Media}")

print(f"Quantidade de numeros divisiveis por 3: {Quantidade}")
print(f"A soma dos numeros: {Soma}")
