nome = input()
salario = float(input())
bonus = float(input())

palavra = (salario - bonus) // (salario * 0.01)
total = salario + bonus

print(f"{nome} traduziu {palavra:.0f} palavras e recebeu {total:.2f}")