import pandas as pd

df = pd.read_csv('data.csv')

print(df.to_string())

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)

print(myvar)
print(pd.__version__)

a = [1, 7, 2]

myvar1 = pd.Series(a)

print(myvar1)

a = [1, 7, 2]

myvar2 = pd.Series(a, index = ["x", "y", "z"])

print(myvar2["y"])

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar3 = pd.Series(calories)

print(myvar3)

myvar4 = pd.Series(calories, index = ["day1", "day2"])

print(myvar4)


data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

myvar5 = pd.DataFrame(data,index = ["day1", "day2", "day3"])

mu = pd.concat(myvar1,myvar5,axis=0)
print(myvar5)