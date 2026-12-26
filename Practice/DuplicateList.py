customer_ids = [101, 102, 103, 101, 104, 102, 105, 103]
duplicate_ids = []
duplicate_ids2 =[]

for i in customer_ids:
    if i in duplicate_ids:
        if i not in duplicate_ids2:
            duplicate_ids2.append(i)
        continue
    duplicate_ids.append(i)


print(duplicate_ids2)