# Média dos números pares até N

Numero = int(input("Digite um numero: "))

Quantidade = 0
Soma = 0
Contador = 1

while Contador <= Numero:
    if Contador % 2 == 0:
        Quantidade += 1
        Soma += Contador
        Contador += 1
    else:
        Contador += 1

Media = Soma / Quantidade

print(f"Soma: {Soma}")
print(f"Quantidade de pares: {Quantidade}")
print(f"Media: {Media}")