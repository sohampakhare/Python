import pandas as pd

import  numpy as np

marks=np.array([
    [15,20,45,32],
    [73,65,98,78],
    [13,24,48,62],
    [85,53,25,63],
])

data={
    "python":[23,43,55,64,64],
    "DSA":[54,55,44,66,44],
    "adbms":[55,22,16,44,50],
    "NT":[45,84,22,88,77]
}

# df=pd.DataFrame(data)
# print(df)

# #dataframe properties

# print(df.shape)
# print(df.columns)
# print(df.index)
# print(df.size)
# print(df.dtypes)



marks=pd.Series([15,20,45,32])
print(marks)
#create series with custom index

marks=pd.Series([23,44,55,66,84],["soham","om","sam","manii","priya"])
print(marks)

#series operations

print(marks.mean())
print(marks.max())
print(marks.min())
print(marks.count())
print(marks.sum())