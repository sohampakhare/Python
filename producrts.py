import pandas as pd
data = {
    "Name" : ["Prithvi","Vaibhav","Atharv","Shruti","Abhilasha"],
    "Python" : [15,43,44,75,72],
    "DSA" : [45,35,86,98,12],
    "DBMS" : [56,89,57,63,72],
    "NT" : [78,85,96,88,82]
}
df = pd.DataFrame(data)
# print(df.shape)
# print(df.columns)
# print(df.index)
# print(df.size)
# print(df.dtypes)

# selecting rows and columns
# selecting 1 column
# print(df["Name"])

# # select multiple columns at a time
# print(df[["Name","Python","DSA"]])

# # selecting rows
# print(df.loc[0])
# print(df.loc[1:3])

# ### Basic Operations on Dataframe
# # adding a new column

# df["Total"] = df["Python"] + df["DSA"] + df["DBMS"] + df["NT"]
# print(df)
# print(df.shape)

# # calculate average
# # print(marks.mean(axis = 0)) #columns wise approach
# # print(marks.mean(axis = 1)) #row wise approach
# df["Average"] = df[["Python","DSA","DBMS","NT"]].mean(axis=1)
# print(df)
# print(df.shape)

# # rename a column
# df.rename(columns={"NT":"Net Tech"},inplace=True)
# print(df)

# # delete a column
# df.drop(columns={"Average"},inplace=True)
# print(df)


# #Working with csv using pandas
df = pd.read_csv("C:\imcc\python\sales.csv")
# print(df)

# # exploring and understanding dataset
# # display first five records
# print(df.head())

# # display last five records
# print(df.tail())

# #Check the number of rows and columns
# print(df.shape)

# # understand column datatype and not null values
# print(df.info())

# # statistical summary of the dataset
# print(df.describe())

# # unique category
# print(df["Category"].unique())

# # count the occurence of each unique category
# print(df["Category"].value_counts())

# # filtering and sorting
# exp_prod = df[df["Price"]>100]
# print(exp_prod)

# # filtering and sorting based on multiple conditions
# result = df[
#     (df["Category"] == "Electronics") &
#     (df["Price"] > 50)
# ]

# # sort the products by price
# sorted_df = df.sort_values(
#     by="Price",
#     ascending=False
# )
# print(sorted_df)

# sorted_df = df.sort_values(
#     by=["Price","Category"],
#     ascending=[False,True]
# )
# print(sorted_df)

#Handling missing values and duplicate data
# data = {
#     "Name" : ["Rohan","Harshita","Chitra","Rohan","Ameya","Chitra"],
#     "Marks" : [85,75,None,85,None,74],
#     "Attendance" : [72,56,None,85,72,None]
# }

# df = pd.DataFrame(data)
# print(df)

# # identify missing values
# print(df.isnull())

# # count the missing values column wise
# print(df.isnull().sum())

# # remove records containing missing values
# clean = df.dropna()
# print(clean)

# # fill the missing values
# df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
# df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
# print(df)

# # identify duplicate records
# print(df.duplicated(subset=["Name"]))

# df["Revenue"] = df["Quantity"] * df["Price"]
# print(df)

# # create category based on price
# df["Price_Category"] = df["Price"].apply(
#     lambda x: "Premium" if x > 100
#     else "Medium" if x >= 30
#     else "Budget"
# )

# print(df[["Product","Price","Price_Category"]])
# print("\n")
# df["Discount"] = df["Price"] * 0.10
# df["Disc_Price"] = df["Price"] - df["Discount"]
# print(
#     df[[
#         "Product",
#         "Price",
#         "Discount",
#         "Disc_Price"
#     ]]
# )
# print("\n")

# #calculate the  revenue categ




# #calculate total aquantity sold category
# category_qty=df.groupby("")


# #calculate multipal aggregate values
# category_report=df.groupby("Category").agg(

#     total_ord=('Order_ID',"count"),
    
#     total_qty=('Quantity',"sum"),
#     total_rev=('Revenue',sum),

# )

#overall sales summary

#3############################################################################################


#combining datasets -concat and merge

#concatenating dataframes
# group1=pd.DataFrame({
#     "Name":["Soham","Manii"],
#     "Marks":[85,65]
# })
# group2=pd.DataFrame({
#     "Name":["Abhi","Om"],
#     "Marks":[75,35]
# })

# combined=pd.concat(
#     [group1,group2],
#     ignore_index=True
#     )
# print(combined)


# #Mergig two dataframes
# student=pd.DataFrame({
#     "Rno":[101,102,103],
#     "Name":["Soham","Manii","om"],
    
# })

# marks=pd.DataFrame(
#     {
#      "Rno":[101,102,103],
#      "Python" : [15,43,44],
#      "DSA" : [45,35,86],
#      "DBMS" : [56,89,57], 
#      "NT" : [78,85,96]
#     }
# )
# print(marks)

# combined=pd.concat(
#     [student,marks],
#     ignore_index=False
#     )
# print(combined)

 