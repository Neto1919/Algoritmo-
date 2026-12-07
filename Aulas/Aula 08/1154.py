idade = int(input())

quantidade = 0
soma = 0

while idade >= 0:
    quantidade += 1
    soma += idade
    idade = int(input())

media = soma / quantidade

print(f"{media:.2f}")