Idade = int(input("Qual e a sua idade: "))

if Idade <= 12:
    print("Criança")
elif Idade > 13 and Idade <= 17:
    print("Adolescente")
elif Idade > 18 and Idade <=59:
    print("Adulto")
else:
    print("Idoso")