def primo(numero):
    if numero < 2:
        return False

    for contador in range(2, numero):
        if numero % contador == 0:
            return False

    return True

def soma(n):
    if n == 0:
        return 0    
    elif primo(n):
        return n + soma(n - 1)
    else:
        return soma(n - 1)

n = int(input())

print(soma(n))