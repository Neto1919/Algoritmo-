print("\n###################################################")
print("################## COFRE DIGITAL ##################")
print("###################################################")
print()

Senha = int(input("Digite a senha: "))

listaSenha = [9, 8, 7, 6, 2]
tetativaSenha = list(map(int, str(Senha)))

tetativas = 7

while tetativaSenha != listaSenha:

    posicaoErada = 0
    contador = 0
    indice = 0

    for teste in tetativaSenha:
        if teste == 9 and indice == 0:
            contador += 1
        elif teste == 9:
            posicaoErada += 1

        if teste == 8 and indice == 1:
            contador += 1
        elif teste == 8:
            posicaoErada += 1

        if teste == 7 and indice == 2:
            contador += 1
        elif teste == 7:
            posicaoErada += 1

        if teste == 6 and indice == 3:
            contador += 1
        elif teste == 6:
            posicaoErada += 1

        if teste == 2 and indice == 4:
            contador += 1
        elif teste == 2:
            posicaoErada += 1

        indice += 1

    print("Resultado")
    print(f"\n {contador} dígito na posição correta.")
    print(f"\n {posicaoErada} dígitos existem, mas estão em posições erradas.")

    if tetativas == 1:   
        break
    else:
        tetativas -= 1
    
    print(f"{tetativas} Tentativas restantes.")

    tetativaSenha.clear()
    Senha = int(input("Digite novamente a senha: "))
    print()
    tetativaSenha = list(map(int, str(Senha)))

if tetativas == 1:
    print("\n Acabou todas as chanses que teve")
else:
    print("\n Senha correta! Cofre aberto.")
    print("\n###################################################")
    print("################## COFRE ABERTO ###################")
    print("############# PREMIO: 100.000.000.000 #############")
    print("###################################################")
    print()
