transactions = [
    {"txn_id": 101, "customer": "A", "amount": 500},
    {"txn_id": 102, "customer": "B", "amount": 700},
    {"txn_id": 103, "customer": "A", "amount": 500},
    {"txn_id": 104, "customer": "C", "amount": 900},
    {"txn_id": 105, "customer": "B", "amount": 700},
    {"txn_id": 106, "customer": "A", "amount": 500},
    {"txn_id": 107, "customer": "D", "amount": 300},
]

seen_customer=set()
seen=set()
dict_new = {}
for entry in transactions:
    key=(entry["customer"],entry["amount"])
    if key not in dict_new:
        dict_new[key]=1
    elif key in dict_new:
        dict_new[key]+=1
print(dict_new)
