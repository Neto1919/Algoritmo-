def primo(n):
    if n < 2:
        return False

    for contador in range(2, n):
        if n % contador == 0:
            return False

    return True

def soma(lista):
    return sum(lista)

lista = []
contador = 2

while len(lista) < 100:
    if primo(contador):
        lista.append(contador)
        contador += 1
    else:
        contador += 1

print(soma(lista))