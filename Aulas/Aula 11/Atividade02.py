def formula(a1, n, razao, soma):
    if n == 0:
        return soma
    
    temos = a1 + (n - 1) * razao
    return formula(a1, n - 1, razao, soma + temos)
        

a1 = int(input())
n = int(input())
razao = int(input())
soma = 0

print(formula(a1, n, razao, soma))