def fatorial(numero):
    fat = 1

    for contador in range(1, numero + 1):
        fat *= contador

    return fat

while True:
    try:
        Soma = 0

        num1, num2 = map(int, input().split())

        Soma = (fatorial(num1)) + (fatorial(num2))

        print(Soma)
    except EOFError:
        break