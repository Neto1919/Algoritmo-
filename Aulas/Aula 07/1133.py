x = int(input())
y = int(input())

maior = 0
menor = 0

if x > y:
    maior = x
    menor = y
else:
    maior = y
    menor = x

for contador in range(menor + 1, maior):
    if contador % 5 == 2 or contador % 5 == 3:
        print(contador)