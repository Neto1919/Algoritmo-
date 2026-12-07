def extra(money, novo):
    salario = money + novo
    print(f"Novo salario: {salario:.2f}")
    print(f"Reajuste ganho: {novo:.2f}")

money = float(input())

if money <= 400:
    novo = money * 0.15
    extra(money, novo)
    print("Em percentual: 15 %")
else:
    if money > 400 and money <= 800:
        novo = money * 0.12
        extra(money, novo)
        print("Em percentual: 12 %")
    else:
        if money > 800 and money <= 1200:
            novo = money * 0.10
            extra(money, novo)
            print("Em percentual: 10 %")
        else:
            if money > 1200 and money <= 2000:
                novo = money * 0.07
                extra(money, novo)
                print("Em percentual: 7 %")
            else:
                if money > 2000:
                    novo = money * 0.04
                    extra(money, novo)
                    print("Em percentual: 4 %")