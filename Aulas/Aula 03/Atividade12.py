import math

graus = int(input("Digite um numero: "))

radianos = math.radians(graus)

sen = radianos - (radianos ** 3 / 6) + (radianos ** 5 / 120)

cos = 1 - (radianos ** 2 / 2) + (radianos ** 4 / 24)

tg = sen / cos

print(f"O angulo {graus}°, o seno e {sen}, o cosseno {cos} e o tangente {tg}")