n = int(input())

for i in range(n):
    a, b = map(int, input().split())

    if a > b:
        a, b = b, a

    soma = 0
    for i in range(a+1, b):

        ehPrimo = True
        for j in range(2, i):
            if i % j == 0:
                ehPrimo = False
                break

        if ehPrimo:
            soma += 1

    print(soma)