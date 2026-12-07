while True:
    try:
        texto = input()
    except EOFError:
        break

    resultado = ""
    maisucula = True

    for contador, letra in enumerate(texto):
        if letra == " ":
            resultado += " "
        else:
            if maisucula:
                resultado += letra.upper()
            else:
                resultado += letra.lower()

            maisucula = not maisucula    

    print(resultado)