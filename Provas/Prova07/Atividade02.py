def contaLetras(texto):

    atual = None
    cont = 0
    resultado = ""

    for c in texto:

        if atual == None:
            atual = c
            cont = 1
        elif c == atual:
            cont += 1
        else:
            resultado += atual + str(cont)
            atual = c
            cont = 1

    resultado += atual + str(cont)

    return resultado

texto = input()
print(contaLetras(texto))