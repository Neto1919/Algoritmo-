HoraN, MinutoN, SegundosN = map(int, input().split())
HoraF, MinutoF, SegundosF = map(int, input().split())

TotalN = HoraN * 3600 + MinutoN * 60 + SegundosN
TotalF = HoraF * 3600 + MinutoF * 60 + SegundosF

if TotalF >= TotalN:
    Intervalo = TotalF - TotalN
else:
    Intervalo = (TotalF + 86400) - TotalN

Horas = Intervalo // 3600
Intervalo = Intervalo % 3600

Minutos = Intervalo // 60
Intervalo = Intervalo % 60

Segundos = Intervalo

print(f"{Horas}:{Minutos}:{Segundos}")