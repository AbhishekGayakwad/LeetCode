transactions = [
    {"txn_id": 101, "customer": "A", "amount": 500},
    {"txn_id": 102, "customer": "B", "amount": 700},
    {"txn_id": 103, "customer": "A", "amount": 500},
    {"txn_id": 104, "customer": "C", "amount": 900},
    {"txn_id": 105, "customer": "B", "amount": 700},
    {"txn_id": 106, "customer": "D", "amount": 300}
]
seen = set()
duplicates = []
def check(entryf: dict,duplicatesf :list,seenf :set) -> list:
    key = (entryf["customer"], entryf["amount"])
    if key in seenf:
        duplicatesf.append(entryf)
    else:
        seen.add(key)

    # return duplicates


for entry in transactions:
    check(entry,duplicates,seen)
print(duplicates)
