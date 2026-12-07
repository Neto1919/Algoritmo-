Temperatura = int(input("Digite a temperatura: "))

if Temperatura >= 15 and Temperatura <= 25:
    print("Temperatura Agradavel")
elif Temperatura < 15:
    print("Temperatura fria")
else:
    print("Temperatura quente")