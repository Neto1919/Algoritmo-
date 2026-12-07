duracao = int(input())

horas = duracao // 3600
duracao %= 3600

minutos = duracao // 60
duracao %= 60

segundos = duracao

print(f"{horas}:{minutos}:{segundos}")