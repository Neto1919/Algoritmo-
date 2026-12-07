H1, M1, H2, M2 = map(int, input().split())

Horas = H2 - H1
Minutos = M2 - M1

if Minutos < 0:
    Minutos += 60
    Horas -= 1
    
if Horas < 0:
    Horas += 24
    
if Horas == 0 and Minutos == 0:
    Horas += 24

print(f"O JOGO DUROU {Horas} HORA(S) E {Minutos} MINUTO(S)")