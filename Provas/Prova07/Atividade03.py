def subA(n):
    if n == 0:
            return 0
    return n % 10 - subtracao(n // 10)

def subtracao(n):

    if n == 0:
        return 0

    if n >= 0 and n <= 10:
        return -n

    return subA(n % 10) + subtracao(n // 10)

n = int(input())
print(subtracao(n)) 