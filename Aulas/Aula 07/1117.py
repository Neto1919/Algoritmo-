nota = float(input())

nota1 = 0
nota2 = 0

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