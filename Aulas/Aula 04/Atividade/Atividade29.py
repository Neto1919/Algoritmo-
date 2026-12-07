N1 = int(input("Digite o primeiro numero: "))
N2 = int(input("Digite o segundo numero: "))

Maior = 0
Menor = 0

if N1 > N2:
    Maior = N1
else:
    Maior = N2

if N1 < N2:
    Menor = N1
else:
    Menor = N2

if Maior % Menor == 0:
    print("Esse numero e multiplo de outro")
else:
    print("Esse numero não e multiplo de outro")