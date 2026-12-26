customer_ids = [101, 102, 101, 102, 103]

dict = {}


for i in range(0,len(customer_ids)):
    # sum1=dict.get(customer_ids[i])
    # if dict.get(customer_ids[i]) is None:
    #     sum1 = 0
    dict[customer_ids[i]]= dict.get(customer_ids[i],0) + 1

print(max(dict, key=dict.get))
print(dict)
max1 = 0
dict1={}
for id,count in dict.items():
    if count>max1:
        max1=count
        dict1={id:count}
    elif count==max1:
        dict1[id]= count
print(list(dict1.keys()))

