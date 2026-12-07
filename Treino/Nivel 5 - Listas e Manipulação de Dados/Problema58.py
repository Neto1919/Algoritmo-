# Somar valores acima da média

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Quantidade = 0
Soma = 0
SomaN = 0

for num in Lista:
    Quantidade += 1
    Soma += num

Media = Soma / Quantidade

for corre in Lista:
    if corre > Media:
        SomaN += corre

print(f"Media dos numero: {Media}")
print(f"Soma do numero acima da media: {SomaN}")