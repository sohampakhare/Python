#import require librearies

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load the tips dataset
tips=sns.load_dataset("tips")
print(tips)


#Extract total bill and tip 
total_bill_np=tips["total_bill"].to_numpy()
tip_np=tips['tip'].to_numpy()

print("total bills [ten recod only]",total_bill_np[:10])
print("total tips",tip_np[:10])

#2




#3 fill missing tip with the median
median_tip=tips['tip'].median()
tips['tip']=tips["tip"].fillna(median_tip)
print("\nmedian tip: ",median_tip)
print("\nmissing tip aftef peffing",tips["tip"].isna().sum())

#4rank customer by tip persentaqge
tips["tip_pecentage"]=(tips['tip']/tips["total_bill"])*100
tips["tip_rank"]=tips["tip_pecentage"].rank(ascending=False)

print("\n top 5 ranked cust by persentage")
print(tips[["total_bill","tip",'tip_pecentage','tip_rank']].head())

#5. scatter p,loat  total bill vs tips

plt.figure(figsize=(8,6))
plt.scatter(tips["total_bill"],tips['tip'])
plt.xlabel("total bill($)")
plt.ylabel('tip($)')
plt.title("scallter plot")
plt.grid(True)
plt.show()