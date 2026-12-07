salario = float(input())

if salario <= 2000:
    print("Isento")
else:
    if salario <= 3000:
        imposto = (salario - 2000) * 0.08
        print(f"R$ {imposto:.2f}")
    else:
        if salario <= 4500:
            imposto = (1000 * 0.08) + ((salario - 3000) * 0.18)
            print(f"R$ {imposto:.2f}")
        else:
            imposto = (1000 * 0.08) + (1500 * 0.18) + ((salario - 4500) * 0.28)
            print(f"R$ {imposto:.2f}")