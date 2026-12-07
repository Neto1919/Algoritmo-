# Maior de dois números

N1 = int(input("Digite o primeiro numero: "))
N2 = int(input("Digite o segundo numero: "))

if N1 > N2:
    print(f"O primeiro numero e maior que o segundo numero: {N1}")
elif N1 < N2:
    print(f"O segundo numero e maior que o primeiro numero: {N2}")
else:
    print(f"Os dois numero são iguais, o primeiro numero: {N1} e o segundo numero: {N2}")