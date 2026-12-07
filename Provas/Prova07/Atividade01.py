def meses(VI, taxa, obj):

    meses = 0
    taxa = taxa / 100

    while VI < obj:
        VI += VI * taxa
        meses += 1

    return meses

valor = float(input("Valor inicial: "))
taxa = float(input("Valor da taxa: "))
obj = float(input("Obejetivo de alcançar: "))

print(meses(valor, taxa, obj))