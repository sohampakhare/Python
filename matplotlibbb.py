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