idade = int(input("Digite sua idade: "))

cal = idade * 365

meses = cal // 30
dias = cal % 30

print(f"A sua idade em meses e dias e {meses} meses e {dias} dias")