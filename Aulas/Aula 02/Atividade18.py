import math

numero = int(input("Digite um numero: "))

quadrado = math.sqrt(numero)

if quadrado * quadrado == numero:
    print(f"O numero {numero} e um quadrado perfeito: {quadrado} x {quadrado}")
else:
    print(f"Esse numero {numero} não e um quadrado perfeito")