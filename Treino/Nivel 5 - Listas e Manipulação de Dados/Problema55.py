# Contar positivos, negativos e zeros

Lista = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

Positivo = 0
Negativo = 0
Zero = 0

for num in Lista:
    if num == 0:
        Zero += 1
    elif num > 0:
        Positivo += 1
    else:
        Negativo += 1

print(f"Numeros Positivos: {Positivo}")
print(f"Numeros Negativos: {Negativo}")
print(f"Zeros: {Zero}")