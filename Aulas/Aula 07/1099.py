n = int(input())

maior = 0
menor = 0

for contador in range(1, n + 1):
    x, y = map(int, input().split())

    if x > y:
        maior = x
        menor = y
    else:
        maior = y
        menor = x

    soma = 0

    for numero in range(menor + 1, maior):
        if numero % 2 != 0:
            soma += numero

    print(soma) 