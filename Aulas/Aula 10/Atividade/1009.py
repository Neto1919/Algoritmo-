def verdendor():
    nome = input("Digite seu nome: ")
    salarioF = float(input())
    verdas = float(input())

    parte = (verdas * 15) / 100
    salarioT = salarioF + parte
    print(f"{salarioT:.2f}")

verdendor()