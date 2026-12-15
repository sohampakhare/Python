


#understand columndatatype and not null
print(df.info())

#display first five
print(df.head())
#last five
print(df.tail())


#satictic summary of dataset
print(df.describe())


#fiun dthe uniqe categary
print(df["category"].unque())


#count of each of unquie category
print(df["category"].values_count())


#Filetring ans Sorting

# product based on price
exp_producr=df[df["price"]>1000]
print(exp_producr)

#filtering the data based on multiple conditions

result=df[
    (df['category']=='Electronics')&
    (df['price']>50)
]

print(result)


#sort the product
sorted_df=df.sort_values(
    by="price",
    ascending=False
)
print(sorted_df)

#sorted based on multipal column 
sort_df=df.sort_values(
    by=["category","price"],
    ascending=[True,False]

)
print(sort_df)