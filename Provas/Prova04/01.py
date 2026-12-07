idade = int(input())

anos = idade // 365
idade = idade % 365

meses = idade // 30
idade = idade % 30

dias = idade

print(anos)
print(meses)
print(dias)