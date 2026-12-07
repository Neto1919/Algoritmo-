A = int(input("Digite um numero: "))
B = int(input("Digite um numero: "))
C = int(input("Digite um numero: "))

if A + B > C:
    print("E um triangulo")

    if A == B == C:
        print("Equilatero")
    elif A == B or A == C or B == C:
        print("Isosceles")
    else: 
        print("Escaleno")

else:
    print("Não e um triangulo")