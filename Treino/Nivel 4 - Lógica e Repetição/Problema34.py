# Soma da tabuada

N = int(input("Digite um numero"))

Soma = 0

for tabuada in range(1, 11):
    tab = N * tabuada
    Soma += tab

    print(f"{N} x {tabuada} = {N * tabuada}")

print(f"A soma da taboada: {Soma}")
