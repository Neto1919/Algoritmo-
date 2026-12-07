try:
    while True:
        s1 = input()
        s2 = input()

        if len(s2) > len(s1):
            s1, s2 = s2, s1

        encontrou = False

        for k in range(len(s2), 0, -1):

            for i in range(len(s2) - k + 1):
                if s2[i:i+k] in s1:
                    print(k)
                    encontrou = True
                    break

            if encontrou:
                break

        if not encontrou:
            print(0)

except EOFError:
    pass