while True:
    try:
        texto = input()
    except EOFError:
        break

    italico = False
    negrito = False
    resultado = ""

    for contador in texto:

        if contador == "_":

            if italico == False:
                resultado += "<i>"
                italico = True
            else:
                resultado += "</i>"
                italico = False

        elif contador == "*":
            if negrito == False:
                resultado += "<b>"
                negrito == True
            else:
                resultado += "</b>"
                negrito == False

        else:   
            resultado += contador

    print(resultado)