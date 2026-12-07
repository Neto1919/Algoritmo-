bomba = int(input())

alcool = 0
gasolina = 0
diesel = 0

while bomba != 4:
    if bomba == 1:
        alcool += 1
    elif bomba == 2:
        gasolina += 1
    elif bomba == 3:
        diesel += 1
    elif bomba <= 0 or bomba > 4:
        bomba = int(input())

    bomba = int(input())

print("MUITO OBRIGADO")
print(f"Alcool: {alcool}")
print(f"Gasolina: {gasolina}")
print(f"Diesel: {diesel}")