def danca(texto, resultado, maiuscula):

    if len(texto) == 0:
        return resultado

    letra = texto[0]
    resto = texto[1:]
    
    if letra == " ":
        resultado += " "
    else:
        if maiuscula:
            resultado += letra.upper()
        else:
            resultado += letra.lower()

        maiuscula = not maiuscula

    return danca(resto, resultado, maiuscula)

while True:
    try:
        texto = input()

        resultado = ""
        maiuscula = True
        
        novo = danca(texto, resultado, maiuscula)
        print(novo)
    except EOFError:
        break