def subA(n):
    if n == 0:
        return 0

    resultado = n % 10
    return resultado - subtracao(n // 10)

def subtracao(n):
    if n == 0:
        return 0

    resultado = n % 10
    return resultado + subtracao(n // 10)

n = int(input())
print(subA(n))