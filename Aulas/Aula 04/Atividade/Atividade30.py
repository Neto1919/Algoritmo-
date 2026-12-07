Nota = int(input("Qual foi sua nota: "))

if Nota >= 7:
    print("Aprovado")
elif Nota < 7 and Nota > 4:
    print("Recuperação")
else: 
    print("Reprovado")