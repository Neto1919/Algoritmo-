# Média dos números positivos

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Quantidade = 0
Soma = 0

for num in Lista:
    if num > 0:
        Quantidade += 1
        Soma += num

Media = Soma / Quantidade

print(f"Quatidade de numeros positivos: {Quantidade}")
print(f"Soma dos numero positvos: {Soma}")
print(f"A media dos numero positivos: {Media}")