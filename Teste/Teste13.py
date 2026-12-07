pos = 0
maior = 0

for contador in range(1, 4):
    n = int(input())
    
    if n > maior:
        maior = n
        pos = contador

print(maior)
print(pos)