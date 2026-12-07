import math

a = int(input("Digite o primeiro numero: "))
b = int(input("Digite o segundo numero: "))
c = int(input("Digite o terceiro numer: "))

if a == 0:
    print("O coeficiente A não pode ser zero")
else:
    delta = b ** 2 - 4 * a * c

if delta < 0:
    print("A equação não possui raízes reais.")
elif delta == 0:
    print("A equação tem uma única raiz real (ou duas iguais)")
else:
    x1 = (- b + delta ** (1/2)) / 2 * a

    x2 = (- b - delta ** (1/2)) / 2 * a

    print(f"O resultado de x1 {x1}, o resultado de x2 {x2}")