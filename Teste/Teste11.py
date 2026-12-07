N1 = float(input())
N2 = float(input())
Operador = input()

if Operador == "+":
    Numero = N1 + N2
    print(Numero)
elif Operador == "-":
    Numero = N1 - N2
    print(Numero)
elif Operador == "*":
    Numero = N1 * N2
    print(Numero)
elif Operador == "/":
    if N1 == 0 or N2 == 0:
        print("Erro")
    else:
        Numero = N1 / N2
        print(Numero)
else:
    print("Erro")