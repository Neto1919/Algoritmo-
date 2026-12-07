def contaCosoantes(texto):

    if texto == "":
        return 0

    texto = texto.upper()

    c = texto[0]

    if c.isalpha() and c not in  "AEIOUÁÀÂ":
       return 1 + contaCosoantes(texto[1:])
    else:
        return contaCosoantes(texto[1:])

texto = input()
print(contaCosoantes(texto))