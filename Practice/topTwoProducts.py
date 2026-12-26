transactions = [
    ("Laptop", 50000),
    ("Mobile", 20000),
    ("Laptop", 60000),
    ("Mobile", 25000),
    ("Laptop", 40000),
    ("Mobile", 30000),
    ("Mobile", 1),
    ("Mobile",1000000),
    ("Mobile",1000000)
]
transaction_dict = {}
for entries in transactions:
    item=entries[0]
    price= entries[1]

    if item not in transaction_dict:
        transaction_dict.update({item:[price]})
    elif item in transaction_dict and price>transaction_dict[item][0]:
        if len(transaction_dict[item])>=2:
            transaction_dict[item].pop()
        transaction_dict[item].insert(0,price)
    elif item in transaction_dict and transaction_dict[item][0]<=price:
        if len(transaction_dict[item])>=2:
            transaction_dict[item].pop()
        transaction_dict[item].insert(-1,price)



print(transaction_dict)