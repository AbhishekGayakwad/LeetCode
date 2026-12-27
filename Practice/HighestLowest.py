transactions = [
    (101, 5000),
    (102, 3000),
    (101, 8000),
    (103, 2000),
    (102, 7000),
    (101, 1000),
    (103, 9000),
    (102, 1500),
    (101, 8000),
    (103, 500)
]

dict_entries={}
for entries in transactions:
    id=entries[0]
    amount=entries[1]
    if id not in dict_entries:
        dict_entries[id]=[amount,amount,1]
    elif (amount>dict_entries[id][0]) and (amount> dict_entries[id][1]):
        temp=dict_entries[id][0]
        dict_entries[id][0] = amount
        # dict_entries[id][1] = temp
        dict_entries[id][2] +=1
    elif amount<dict_entries[id][1]:
        # dict_entries[id][0] = tem
        dict_entries[id][1] = amount
        dict_entries[id][2] +=1
    else:
        dict_entries[id][2] += 1
print(dict_entries)