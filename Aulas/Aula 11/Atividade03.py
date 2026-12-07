def fomular(A, B):
    if B == 0:
        return 1
    else:
        return A * fomular(A, B - 1)

A = int(input())
B = int(input())

print(fomular(A, B))