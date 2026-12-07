def contaLetras(texto):
    atual = None
    cont = 0
    resultado = ""

    for contador in texto:
        if atual == None:
            atual = contador
            cont = 1
        elif contador == atual:
            cont += 1
        else:
            resultado += atual + str(cont)
            atual = contador
            cont = 1

    resultado += atual + str(cont)

    return resultado

texto = input()
print(contaLetras(texto))