roll_numbers = [1, 2, 3, 5, 6, 7, 9, 10]

missing = []

for i in range(1, 11):
    if i not in roll_numbers:
        missing.append(i)

print("Missing Roll Numbers:", missing)