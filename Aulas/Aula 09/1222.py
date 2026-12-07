while True:

    try:

        texto, texto1, texto2 = map(int, input().split())

        palavras = input().split()

    except EOFError:
        break

    linha = 1
    caractericas = 0

    for contador in palavras:
        comprimento = len(contador)

        if caractericas == 0:
            caractericas = comprimento
        elif caractericas + 1 + comprimento <= texto2:
            caractericas += 1 + comprimento
        else:
            linha += 1
            caractericas = comprimento


    pagina = (linha + texto1 - 1) // texto1

    print(pagina)