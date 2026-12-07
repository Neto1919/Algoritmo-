Money = float(input("Digite: "))

if Money > 100:
    Desconto = Money * 0.10
    Pagar = Money - Desconto
    print(f"Você vai pagar R${Pagar}. 10% de desconto")
else:
    print(f"Você vai pagar {Money}")