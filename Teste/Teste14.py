N = int(input())

n1 = 0
n2 = 0
n3 = 1

print(n1)
print(n2)
print(n3)

for contador in range(N):
    Soma = n1 + n2 + n3
    print(Soma)

    n1 = n2
    n2 = n3
    n3 = Soma