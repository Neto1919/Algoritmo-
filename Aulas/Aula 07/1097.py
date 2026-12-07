i = 1
j = 7

for contador in range(5):
    print(f"I={i} J={j}")
    print(f"I={i} J={j - 1}")
    print(f"I={i} J={j - 2}")
    i += 2
    j = j + 2