# Fuga em Vice City: O Limite de Estrelas

def busca(mapa, linha, coluna, maxEstrelas, estrelas, visitado):

    if linha < 0 or linha >= len(mapa):
        return False

    if coluna < 0 or coluna >= len(mapa[0]):
        return False

    if mapa[linha][coluna] == '#':
        return False

    if visitado[linha][coluna]:
        return False

    if mapa[linha][coluna] == 'E':
        return True

    if mapa[linha][coluna] == 'P':
        estrelas += 1

    if estrelas > maxEstrelas:
        return False

    visitado[linha][coluna] = True

    resultado = (
        busca(mapa, linha + 1, coluna, maxEstrelas, estrelas, visitado) or
        busca(mapa, linha - 1, coluna, maxEstrelas, estrelas, visitado) or
        busca(mapa, linha, coluna + 1, maxEstrelas, estrelas, visitado) or
        busca(mapa, linha, coluna - 1, maxEstrelas, estrelas, visitado)
    )

    visitado[linha][coluna] = False

    return resultado

def consegue_escapar(mapa, maxEstrelas):

    linha_inicio = 0
    coluna_inicio = 0

    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):
            if mapa[linha][coluna] == 'S':
                linha_inicio = linha
                coluna_inicio = coluna

    visitado = [
        [False for coluna in linha] for linha in mapa
    ]

    return busca(mapa, linha_inicio, coluna_inicio,
                 maxEstrelas, 0, visitado)

def menor_nivel_procurado(mapa):

    totalEstrelas = sum(linha.count('P') for linha in mapa)

    for limite in range(totalEstrelas + 1):

        if consegue_escapar(mapa, limite):
            return limite

    return -1

mapa = [
    ['S', 'P', 'P', 'E'],
    ['.', '#', 'P', '.'],
    ['.', '.', '.', '#']
]

menor = menor_nivel_procurado(mapa)

if menor != -1:
    print("Lucia e Jason conseguiram escapar!")
    print(f"Menor nível de procurado necessário: {menor} estrela(s).")
else:
    print("Lucia e Jason não conseguiram escapar!")