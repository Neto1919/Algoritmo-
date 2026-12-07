menor = int(input())
posicao = 1

if menor >= 0:
    
    i = 2
    n = int(input())
    while n > 0:
        if n < menor:
            menor = n
            posicao = 1
        i += 1
        n = int(input())

print(menor)
print(posicao)