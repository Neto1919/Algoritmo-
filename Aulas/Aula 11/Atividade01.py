def fibonacci(n, elemento1, elemento2):

    if len(lista) == n:
        return lista
    else:
        soma = elemento1 + elemento2
        lista.append(soma)
        
        elemento1 = elemento2
        elemento2 = soma
        return fibonacci(n, elemento1, soma)

while True:
    try:
        elemento1 = 0
        elemento2 = 1

        lista = [0, 1]

        n = int(input())

        if n == -1:
            break

        print(fibonacci(n, elemento1, elemento2))
    except EOFError:
        break