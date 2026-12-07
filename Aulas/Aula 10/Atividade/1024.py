def criptografia():
    criptografia = str(input())

    criptografado = ""

    for invesor in criptografia:
        if invesor.isalpha():
            primeira = chr(ord(invesor) + 3)
            criptografado += primeira
        else:
            criptografado += invesor

    segunda = criptografado[::-1] 

    criptografadoFinal = segunda[:len(segunda)//2]

    for final in range(len(segunda)//2, len(segunda)):
            criptografadoFinal += chr(ord(segunda[final]) - 1)

    return criptografadoFinal

teste = int(input())

for contador in range(teste):
    print(criptografia())