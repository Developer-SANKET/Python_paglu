numbers = [2, 2, 2, 4, 6, 9]
uniques = []

for num in numbers:   # use a different variable name
    if num not in uniques:
        uniques.append(num)

print(uniques)