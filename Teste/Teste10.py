DiaN, HoraN, MinutosN, SegudosN = map(int, input().split())
DiaF, HoraF, MinutosF, SegudosF = map(int, input().split())

TotalN = DiaN * 86400 + HoraN * 3600 + MinutosN * 60 + SegudosN
TotalF = DiaF * 86400 + HoraF * 3600 + MinutosF * 60 + SegudosF

if TotalF >= TotalN:
    N = TotalF - TotalN
else:
    N = (TotalF + 2592000) - TotalN

Dia = N // 86400
N = N % 86400

Horas = N // 3600
N = N % 3600

Minutos = N // 60

Segundos = N % 60

print(f"{Dia} dia(s)")
print(f"{Horas} hora(s)")
print(f"{Minutos} minuto(s)")
print(f"{Segundos} segundo(s)")