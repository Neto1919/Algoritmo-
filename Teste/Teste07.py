Salario = float(input("Digite seu salario: "))

if Salario <= 1500:
    Novo = Salario + (Salario * 0.15)
    print(f"Novo salario: {Novo}")
if Salario > 1500 and Salario <= 3000:
    Novo = Salario + (Salario * 0.10)
    print(f"Novo salario: {Novo}")
if Salario > 3000:
    Novo = Salario + (Salario * 0.05)
    print(f"Novo salario: {Novo}")