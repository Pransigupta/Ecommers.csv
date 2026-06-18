import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.DataFrame({
    "Order_Id": [101, 102, 103, 104, 105, 106],
    "Product": ["Laptop", "Shoes", "Mobile", "T-shirt", "", "Headphones"],
    "Salary": [50000, 4500, 60000, 55000, 48000, 52000],
    "city": ["Jaipur", "Delhi", "Mumbai", "Jaipur", "Delhi", "Mumbai"],
    "Quantity": [2, 3, 1, 4, 5, 2]
})

print(df)
print(df.info())
print(df.isnull().sum())  # check whether it is null or not
print(df.head()) 
print(df[df["Product"] ==""])# checking the product is empty or not
print(df)

# creating revenue = salary * quantity
df["Revenue"] = df["Salary"] * df["Quantity"]
print(df)

# to find total revenue
total_revenue = np.sum(df["Revenue"])
print("Total Revenue =", total_revenue)

# to find avg salary
avg_salary = np.mean(df["Salary"])
print("Maximum Revenue = ", avg_salary)

 # to find min revenue
min_revenue = np.min(df["Revenue"])
print(" Minimum Revenue = ", min_revenue)

# to find max revenue 
max_revenue = np.max(df["Revenue"])
print(" Maximum Revenue = ", max_revenue)

city_revenue = df.groupby("city")["Revenue"].sum()
print(city_revenue)

city_revenue.plot(kind="bar")

plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue")

plt.show()

# pie chart
plt.pie(
    city_revenue,
    labels=city_revenue.index,
    autopct="%1.1f%%"
)

plt.title("Revenue Share by City")

plt.show()