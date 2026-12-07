A = float(input("Digite um numero: "))
B = float(input("Digite um numero: "))
C = float(input("Digite um numero: "))

Delta = (B ** 2) - (4 * A * C)

X1 = (- B + Delta ** (1/2)) / 2 * A
X2 = (- B - Delta ** (1/2)) / 2 * A

print(f"O X1 e: {X1}")
print(f"O X2 e: {X2}")