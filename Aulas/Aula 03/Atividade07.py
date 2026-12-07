numero = int(input("Quantos segundos: "))

hora = numero / 3600
minutos = hora / 60
segundos = minutos / 60

print(f"Os segundos [{numero}] tem {hora} horas, {minutos} minutos e {segundos} segundos")