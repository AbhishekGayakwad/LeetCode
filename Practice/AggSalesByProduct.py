sales = [("Laptop", 50000),
    ("Mobile", 20000),
    ("Laptop", 30000),
    ("Tablet", 15000),
    ("Mobile", 10000),
    ("Laptop", 20000)
]

result={}

for product, amount in sales:
    if product in result:
        result[product]+=amount
    else:
        result[product]=amount

print(result)
