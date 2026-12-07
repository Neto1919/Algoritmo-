def strig(texto):
    if len(texto) == 1:
        return int(texto)
    else:
        return int(texto[0]) * strig(texto[1:])

texto = input()

print(strig(texto))