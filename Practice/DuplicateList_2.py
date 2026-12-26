customer_ids = [101, 102, 103, 101, 104, 102, 105, 103]
single_ids = set()
duplicate_ids2 =set()

for i in range(0,len(customer_ids)):
    if customer_ids[i] not in single_ids:
        single_ids.add(customer_ids[i])
    else:
        duplicate_ids2.add(customer_ids[i])


print(duplicate_ids2)