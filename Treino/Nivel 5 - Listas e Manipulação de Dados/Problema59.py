# Contar números repetidos

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Quantidade = 0

Procurando = int(input("Qual numero você esta procurando: "))

for num in Lista:
    if num == Procurando:
        Quantidade += 1

print(f"O numero {Procurando} aparece {Quantidade} vezes")