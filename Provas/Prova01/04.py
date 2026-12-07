N1 = int(input("Digite quantos segudos: "))

Hora = N1 // 3600
N1 = N1 % 3600

Minutos = N1 // 60
N1 = N1 % 60

Segundos = N1

print(f"Horas: {Hora}. Minutos: {Minutos}. Segudos: {Segundos}")