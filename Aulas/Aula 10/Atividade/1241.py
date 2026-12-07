def nome():
    teste = int(input())

    for contador in range(teste):
        A, B = input().split()

        if A[-len(B):] == B:
            print("encaixa")
        else:
            print("não encaixa")

nome()