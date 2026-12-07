def soma(lista):
    return sum(lista)

inferior = int(input())
superior = int(input())

lista = []

for contador in range(inferior, superior + 1):
    lista.append(contador ** 2)

print(soma(lista))