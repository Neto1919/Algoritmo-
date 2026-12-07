lista = []

for contador in range(10):
    nome = str(input("Digite um nome: "))
    lista.append(nome)

lista.sort(reverse=True)
print(lista)