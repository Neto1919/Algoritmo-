# Média dos números da lista

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Quantidade = 0
Soma = 0

for num in Lista:
    Quantidade += 1
    Soma += num

Media = Soma / Quantidade

print(f"A soma dos numeros: {Soma}")
print(f"A media dos numeros: {Media}")