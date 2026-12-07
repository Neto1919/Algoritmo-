teste = int(input())

for contador in range(teste):
    texto = str(input())
    total = 0

    for leitor in texto:
        if leitor == "1":
            total += 2
        elif leitor == "2" or leitor == "3" or leitor == "5":
            total += 5
        elif leitor == "4":
            total += 4
        elif leitor == "6" or leitor == "9" or leitor == "0":
            total += 6
        elif leitor == "7":
            total += 3
        elif leitor == "8":
            total += 7

    print(f"{total} leds")