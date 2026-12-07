def palíndromo(texto):
    if len(texto) <= 1:
        return "É palíndromo"
    elif texto[0] != texto[-1]:
        return "Não é palíndromo"
    else:
        return palíndromo(texto[1:-1])

texto = input()

print(palíndromo(texto))