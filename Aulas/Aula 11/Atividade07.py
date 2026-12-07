def eventos(n, d):
    if n == 0:
        return 0
    else:
        if n % 10 == d:
            return 1 + eventos(n // 10, d)
        else:
            return eventos(n // 10, d)

n = int(input())
d = int(input())

print(eventos(n, d))