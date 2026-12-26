
transactions = [
    (101, "Laptop", 50000),
    (102, "Mobile", 20000),
    (101, "Laptop", 50000),
    (103, "Tablet", 15000),
    (102, "Mobile", 20000),
    (104, "Laptop", 30000)
]

seen = set()
result = []

for  i in transactions:
    transactiopnId = i[0]
    if transactiopnId not in seen:
        seen.add(transactiopnId)
        result.append(i)


print(list(result))