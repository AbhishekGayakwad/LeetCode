# transactions = [
#     ("Laptop", 99990000),
#     ("Mobile", 20000),
#     ("Laptop", 60000),
#     ("Mobile", 25000),
#     ("Laptop", 40000),
#     ("Laptop", 4000000),
#     ("Mobile", 30000),
#     ("Mobile", 1),
#     ("Mobile",1000000),
#     ("Mobile",70000),
#     ("Mobile",50000)
# ]

transactions = [
    ("Laptop", 1),
    ("Laptop", 50000),
    ("Laptop", 50000),
    ("Laptop", 60000)
]
transaction_dict = {}
for entries in transactions:
    item=entries[0]
    price= entries[1]
    if item not in transaction_dict:
        transaction_dict[item]=[price,0]
    elif (price > transaction_dict[item][0]) and (transaction_dict[item][0] >transaction_dict[item][1]):
        temp=transaction_dict[item][0]
        transaction_dict[item][0]=price
        transaction_dict[item][1]=temp
    elif price < transaction_dict[item][0] and ( transaction_dict[item][1] is None  or price > transaction_dict[item][1] ):
        transaction_dict[item][1]=price



print(transaction_dict)