def money(valorInicial, taxa, objetivo):
    meses = 0

    while valorInicial < objetivo:
        valorInicial += valorInicial * (taxa / 100)
        meses += 1

    return meses

valorInicial = float(input())
taxa = int(input())
objetivo = float(input())

print(money(valorInicial, taxa, objetivo))