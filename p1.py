employees = ["John", "Alice", "John", "David", "Alice", "Peter"]

duplicate = []

for emp in employees:
    if employees.count(emp) > 1 and emp not in duplicate:
        duplicate.append(emp)

print("Duplicate Employees:", duplicate)