# Remover números repetidos

Lista = []
Nova = []

for contador in range(10):
    numero = int(input("Digite um numero: "))

    Lista.append(numero)

for num in Lista:
    if num not in Nova:

        Nova.append(num)

print(f"Lista original = {Lista}")
print(f"Lista sem repetição = {Nova}")