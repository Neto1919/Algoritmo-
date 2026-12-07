qtd = int(input())

caixas40 = qtd // 40
qtd = qtd % 40

caixas20 = qtd // 20
qtd = qtd % 20

caixas10 = qtd // 10
qtd = qtd % 10

caixas5 = qtd // 5
qtd = qtd % 5

caixas1 = qtd  

total = caixas40 + caixas20 + caixas10 + caixas5 + caixas1

print(total)