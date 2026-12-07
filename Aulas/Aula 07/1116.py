numero = int(input())

for contador in range(numero):
    n1, n2 = map(float, input().split())
    
    if n2 == 0:
        print("divisão imposivel")
    else:
        div = n1 / n2
        print(div)