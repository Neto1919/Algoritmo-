def livro(texto):
    if len(texto) <= 1:
        return texto
    else:
        return livro(texto[1:]) + texto[0]

texto = input()

print(livro(texto))    