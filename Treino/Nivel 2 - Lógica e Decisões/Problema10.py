# Maior de 3 números + empate

N1 = int(input("Digite o primeiro numero: "))
N2 = int(input("Digite o segundo numero: "))
N3 = int(input("Digite o terceiro numero: "))

if N1 == N2 == N3:
    print(f"Os treis numero são iguais: {N1}")

elif N1 == N2 and N1 > N3:
    print(f"O primeiro e o segundo numero são iguais: {N1}")

elif N1 > N2 and N1 > N3:
    print(f"O primeiro numero e maior: {N1}")

elif N2 == N3 and N2 > N1:
    print(f"O segundo e o terceiro numero são iguais: {N2}")

elif N2 > N1 and N2 > N3:
    print(f"O segundo numero e maior: {N2}")

elif N3 == N1 and N3 > N2:
    print(f"O primeiro e o terceiro são iguais: {N3}")

else:
    print(f"O terceiro numero e maior: {N3}")