#Create a simple Pandas Series from a list:

import pandas as pd

a = [1, 7, 2, 10, 11, 15, 20, 25, 30, 35]
b = ["ali", "ahmed", "safia"]
c = [100, 700, 200]

myvar = pd.Series(a)
myvarA = pd.Series(b)
myvarC = pd.Series(c)

print(myvar)
print(myvarA)
print(myvarC)
print(myvar[0])

