customer_ids = [101, 102, 103, 101, 104, 102, 105]

unique_ids = []

for cid in customer_ids:
    if cid not in unique_ids:
        unique_ids.append(cid)

print("Unique Customer IDs:", unique_ids)