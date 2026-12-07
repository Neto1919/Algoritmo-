nota1 = 0
nota2 = 0
novo = 0

while novo != 2:
    nota = float(input())

    while nota < 0 or nota > 10:
        print("nota invalida")
        nota = float(input())

    nota1 = nota

    nota = float(input())

    while nota < 0 or nota > 10:
        print("nota invalida")
        nota = float(input())

    nota2 = nota

    media = (nota1 + nota2) / 2

    print(f"media = {media:.2f}")
    
    print("novo calculo (1-sim 2-nao)")
    calculo = int(input())

    while calculo != 1 and calculo != 2:
        print("novo calculo (1-sim 2-nao)")
        calculo = int(input())

    novo = calculo