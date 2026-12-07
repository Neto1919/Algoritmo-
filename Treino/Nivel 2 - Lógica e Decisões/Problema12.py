# Bolsa de estudos

Nota01 = int(input("Qual e a sua primeira nota: "))
Nota02 = int(input("Qual e a sua segunda nota: "))
Nota03 = int(input("Qual e a sua terceira nota: "))
Renda = int(input("Qual e a sua renda familiar:"))

Media = (Nota01 + Nota02 + Nota03)/3

if Media >= 9 or Renda <= 1500:
    print("Ganhou bolsa")
else:
    print("Não ganhou bolsa")