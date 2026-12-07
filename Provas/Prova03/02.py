nome = input()
salario = float(input())
total = float(input())

palavra = (total - salario) // (salario * 0.01)

print(f"{nome} traduziu {palavra:.0f} palavras")