# Maior de 3 números

N1 = int(input("Digite o primeiro numero: "))
N2 = int(input("Digite o segundo numero: "))
N3 = int(input("Digte o terceiro numero: "))

if N1 > N2 and N1 > N3:
    print(f"O primeiro numero e maior: {N1}")
elif N2 > N1 and N2 > N3:
    print(f"O segundo numero e maior: {N2}")
else:
    print(f"O terceiro numero e maior: {N3}")