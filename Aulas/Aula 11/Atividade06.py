def positivo(numero, soma):
    if numero == 0:
        return soma

    return positivo(numero - 1, soma + numero)

while True:
    try:
        numero = int(input())
        soma = 0

        if numero < 0:
            break

        print(positivo(numero, soma))

    except EOFError:
        break