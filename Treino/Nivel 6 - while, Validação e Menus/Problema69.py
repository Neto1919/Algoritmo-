# Contar números até digitar 0

Numero = int(input())

Quantidade = 0

while Numero != 0:
    Quantidade += 1
    Numero = int(input())

print(f"Quantidade: {Quantidade}")