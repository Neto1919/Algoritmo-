N1 = float(input("Digite o primiro raio: "))
N2 = float(input("Digite o segundo raio: "))

circulo01 = N1 // 2

circulo02 = N2 // 2

if circulo01 > circulo02:
    print("O circulo 01 e maior que circulo 02")
elif circulo01 >= circulo02:
    print("Os dois são iguais")
else:
    print("O circulo 02 e maior que circulo 01")