import pandas as pd

data={
    "python":[23,43,55,64,64],
    "DSA":[54,55,44,66,44],
    "adbms":[55,22,16,44,50],
    "NT":[45,84,22,88,77]
}

df=pd.DataFrame(data)
print(df)

#dataframe properties

print(df.shape)
print(df.columns)
print(df.index)
print(df.size)
print(df.dtypes)
