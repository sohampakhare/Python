import pandas as pd


# #understand columndatatype and not null
# print(df.info())

# #display first five
# print(df.head())
# #last five
# print(df.tail())


# #satictic summary of dataset
# print(df.describe())


# #fiun dthe uniqe categary
# print(df["category"].unque())


# #count of each of unquie category
# print(df["category"].values_count())


# #Filetring ans Sorting

# # product based on price
# exp_producr=df[df["price"]>1000]
# print(exp_producr)

# #filtering the data based on multiple conditions

# result=df[
#     (df['category']=='Electronics')&
#     (df['price']>50)
# ]

# print(result)


# #sort the product
# sorted_df=df.sort_values(
#     by="price",
#     ascending=False
# )
# print(sorted_df)

# #sorted based on multipal column 
# sort_df=df.sort_values(
#     by=["category","price"],
#     ascending=[True,False]

# )
# print(sort_df)



#handling missing values and duplicate data

data={
    "name":["rohan",'manii','soham','om','oriya','priya'],
    "marks":[80,88,None,77,None,44],
    "attendance":[55,44,None,85,None]

}
df=pd.DataFrame(data)
print(pd)

#identify missing values
print(df.innull())

#count the missing values columswise
print(df.innull().sum())

#remove records conaining missing values
clean_df=df.dropna()
print(clean_df)

#fill missing values
df['marks']=df['marks'].fillna(df['marks'].mean())
df['attendance']=df['attendance'].fillna(df['attendance'].mean())
print(df)

#identify duplicate records

print(df.duplicated())

#remove duplicater records 
df=df.drop_duplicates()
print(df)