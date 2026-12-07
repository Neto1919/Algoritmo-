dia = int(input("Dia "))
hora, minuto, segundos = map(int, input().split())

diafinal = int(input("Dia "))
horafinal, minutofinal, segundosfinal = map(int, input().split())

inicio = (dia * 86400) + (hora * 3600) + (minuto * 60) + segundos
fim = (diafinal * 86400) + (horafinal * 3600) + (minutofinal * 60) + segundosfinal

horarioI = (hora * 3600) + (minuto * 60) + segundos
horarioF = (horafinal * 3600) + (minutofinal * 60) + segundosfinal

if horarioF < horarioI:
    dias = (diafinal - dia) - 1
else:
    dias = (diafinal - dia)

tempo = fim - inicio
tempo = tempo % 86400

h = tempo // 3600
tempo = tempo % 3600

m = tempo // 60
tempo = tempo % 60

s = tempo

print(f"{dias} dia(s)")
print(f"{h} hora(s)")
print(f"{m} minuto(s)")
print(f"{s} segundo(s)")