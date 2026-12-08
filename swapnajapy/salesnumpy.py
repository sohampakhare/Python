import numpy as np

sales=np.array([
    [100,120,340,160,135],
    [141,152,153,163,110],
    [132,156,164,152,105]
])

print(sales)

product=np.array(["laptop","Mouse","Headphones","Mobile","Laptop stand"])
#totral sales per product
total_sale=sales.sum(axis=0)
print(total_sale)

#avrage sales per day
daily_avg=sales.mean(axis=0)
print(daily_avg)

#best selling product
print(product[np.argmax(total_sale)])