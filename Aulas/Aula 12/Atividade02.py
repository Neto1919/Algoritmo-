def quantidade(n, total):
    if n == 0:
        return total
    else:
        return quantidade(n // 10, total + 1)

total = 0

n = int(input())

print(quantidade(n, total))