t = int(input())

contador = 0

while contador < t:
    reta = int(input())

    lugar = (reta * (reta + 1)) // 2 + 1

    print(lugar)

    contador += 1