# and + or

Idade = int(input("Qual e a sua idade: "))
Experiencia = int(input("Tem experiencia ?, se sim(1), se não(0): "))
Autorizacao = int(input("Tem autorização especial ?, se sim(1), se não(0): "))

if (Idade >= 18 and Experiencia == 1) or (Idade < 18 and Autorizacao == 1):
    print("Aprovado")

else: 
    print("Não aprovado")