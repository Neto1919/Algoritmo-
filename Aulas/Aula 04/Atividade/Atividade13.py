Ano = int(input("Digite o ano: "))

if (Ano % 4 == 0 and Ano % 100 != 0) or Ano % 100 == 0:
    print("Esse ano e Bissexto")
else:
    print("Esse ano não e Bissexto")