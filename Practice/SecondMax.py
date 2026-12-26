salaries = [50000, 70000, 60000, 90000, 90000, 80000]
salaries_without_duplicates = []


for i in salaries:
    if i not in salaries_without_duplicates:
        salaries_without_duplicates.append(i)

# print(sorted(salaries_without_duplicates)[len(salaries_without_duplicates)-2])


highest = None
second_highest = None

for salary in salaries:
    if highest is None or salary > highest:
        second_highest=highest
        highest=salary
    elif salary != highest and (second_highest is None or salary > second_highest):
        second_highest=salary

print(second_highest)