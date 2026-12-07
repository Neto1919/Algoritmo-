N1, N2, N3 = map(int, input().split())

if N1 <= N2 and N1 <= N3:
    print(N1)

    if N2 <= N3:
        print(N2)
        print(N3)
    else:
        print(N3)
        print(N2)

if N2 <= N1 and N2 <= N3:
    print(N2)

    if N1 <= N3:
        print(N1)
        print(N3)
    else:
        print(N3)
        print(N1)

if N3 <= N1 and N3 <= N2:
    print(N3)

    if N2 <= N1:
        print(N2)
        print(N1)
    else:
        print(N1)
        print(N2)
print()
print(N1)
print(N2)
print(N3)