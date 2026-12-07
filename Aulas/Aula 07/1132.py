x = int(input())
y = int(input())

soma = 0
maior = 0
menor = 0

if y > x:
    maior = y
    menor = x
else:
    maior = x
    menor = y

for contador in range(menor, maior + 1):
    if contador % 13 != 0:
        soma += contador

print(soma)