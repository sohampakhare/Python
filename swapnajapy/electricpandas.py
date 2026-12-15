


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
#

#count of each of unquie category
print(df["category"].values_count())



