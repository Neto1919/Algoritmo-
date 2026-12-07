def portugues(texto):
    if len(texto) == 0:
        return 0
    elif texto[0] in "BbCcDdFfGgHhJjKkLlMmNnPpQqRrSsTtVvWwXxYyZz":
        return 1 + portugues(texto[1:])
    else:
        return portugues(texto[1:])

texto = input()
print(portugues(texto))