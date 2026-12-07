n = int(input())

n1 = 0
n2 = 1

for contador in range(n):
    if contador == n - 1:
        print(n1)
    else:
        print(n1, end=(" "))

    soma = n1 + n2
    n1 = n2
    n2 = soma