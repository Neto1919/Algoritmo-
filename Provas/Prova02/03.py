N1 = int(input("Digite um numero: "))

Horas = N1 // 3600
N1 = N1 % 3600

Minutos = N1 // 60
N1 = N1 % 60

Segundos = N1

print(f"Horas: {Horas}. Minutos: {Minutos}. Segundos: {Segundos}")