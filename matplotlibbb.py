import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")

df["Revenue"] = df["Quantity"]*df["Price"]

category_revenue = df.groupby("Category")["Revenue"].sum()

# category_revenue.plot(
#     kind="bar",
#     color="skyblue",
#     edgecolor="black"
# )
# plt.title("Category wise revenue")
# plt.xlabel("Category")
# plt.ylabel("Revenue")
# plt.xticks(rotation=30)
# plt.show()

category_qty = df.groupby("Category")["Quantity"].sum()

# plt.pie(
#     category_qty,
#     labels=category_qty.index,
#     autopct="%1.1f%%",
#     startangle=90
# )

# plt.show()


# #Histo gram 
# plt.hist(
#     df["Price"],
#     bins=6,
#     color="Orange",
#     edgecolor="green"

# )

# plt.title("Distribuyion of product price")
# plt.xlabel("producr price")
# plt.ylabel("nO of product")
# plt.show()

#scatter plot

# plt.scatter(
#     df["Quantity"],
#     df["Revenue"],
#     color="green",
#     s=80
# )
# plt.title(" Quantity vs revenue")
# plt.xlabel(" Quantgity")
# plt.ylabel(" Revenure")
# plt.grid(True)
# plt.show()



##line plot- revenue by order
plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="green",
    marker="*",
)
plt.title(" revenue across orders")
plt.xlabel(" Order id")
plt.ylabel(" Revenure")
plt.grid(False)
plt.show()

#extract total bill and tip as numpy array
#detect missing values in tip an dtotal bill
#fill missing tip wirh the median
#rank customer by tip percentage
#scattter plot :total bill vs tip
