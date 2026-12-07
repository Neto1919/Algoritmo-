Peso = int(input("Digite seu peso: "))
Altura = float(input("Digite a sua altura: "))

IMC = (Peso / (Altura * Altura))

if IMC < 18.5:
    print("Magreza")
elif IMC >= 18.5 and IMC <= 24.9:
    print("Peso normal")
elif IMC >= 25.0 and IMC <= 29.9:
    print("Sobrepeso")
elif IMC >= 30.0 and IMC <= 39.9:
    print("Obesidade")
else:
    print("Obesidade grave")