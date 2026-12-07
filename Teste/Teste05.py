Money = float(input("Digite quanto deve sacar: "))

if Money <= 0:
    print("Valor invalido")
elif Money % 10 != 0:
    print("Valor invalido")
else:
    print("Saque autorizado")