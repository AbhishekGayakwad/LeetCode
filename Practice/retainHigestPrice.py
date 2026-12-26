transactions = [
    (101, "Laptop", 50000),
    (102, "Mobile", 20000),
    (101, "Laptop", 60000),
    (103, "Tablet", 15000),
    (102, "Mobile", 25000)
]

seen = set()
result = []
transaction={}
for i in transactions:
    price = i[2]
    id = i[0]

    if id not in transaction:
        transaction[id]=i

    elif price> transaction[id][2]:
        transaction[id]=i

result = list(transaction.values())

print(result)