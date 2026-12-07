idade = int(input("Digite a sua idade: "))

if idade < 0:
    print("Não nasceu")
elif idade < 2:
    print("Bebe")
elif idade < 10:
    print("Criaça")
elif idade < 18:
    print("Adolecente")
elif idade >= 18:
    print("Aduto")
else:
    print("Nasceu")