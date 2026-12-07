try:

    while True:
        texto = input()

        saida = ""
        abriuB = False
        abriuI = False
        for c in texto:
            if c == "*":
                if abriuB:
                    saida += "</b>"
                else:
                    saida += "<b>"
                abriuB = not abriuB
            elif c == "_":
                if abriuI:
                    saida += "</i>"
                else:
                    saida += "<i>"
                abriuI = not abriuI
            else:
                saida += c

        print(saida)

except EOFError:
    pass