def soma(lista):
    total = sum(media for aluno, media in lista)
    return total / 40

def notas(n1, n2, n3, n4):
    media = (n1 + n2 + n3 + n4) / 4
    return media

lista = []
pessoas = "Aluno"

for contador in range(1, 41):
    nome = f"{pessoas} {contador}"

    print(f"{nome} notas:")
    n1 = int(input("nota1: "))
    n2 = int(input("nota2: "))
    n3 = int(input("nota3: "))
    n4 = int(input("nota4: "))
    print()
    
    media = notas(n1, n2, n3, n4)

    lista.append((nome, media))

print(lista)
print(soma(lista))