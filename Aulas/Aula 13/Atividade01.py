def maior(lista):
    return max(lista)

def menor(lista):
    return min(lista)

def soma(lista):
    return sum(lista)

lista = []

for contador in range(30):
    numero = int(input("Digite um numero: "))
    lista.append(numero)

print(maior(lista))
print(menor(lista))
print(soma(lista))