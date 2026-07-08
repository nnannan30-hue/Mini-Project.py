customer1 = ["Laptop", "Mouse", "Keyboard", "Monitor"]
customer2 = ["Mouse", "Monitor", "Printer", "Keyboard"]

common = []

for item in customer1:
    if item in customer2:
        common.append(item)
print("Common Products:", common)