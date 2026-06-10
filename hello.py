import pandas as pd
import random
from datetime import datetime, timedelta

# Sample master data
customers = [
    "Ravi", "Priya", "Ram", "Sita", "Kiran", "Anil", "Sneha",
    "Vijay", "Pooja", "Arjun", "Lakshmi", "Manoj", "Deepa",
    "Rakesh", "Nisha"
]

cities = ["Hyderabad", "Bangalore", "Chennai", "Mumbai", "Delhi"]

products = {
    "Electronics": {
        "Mobile": 15000,
        "Laptop": 55000,
        "Tablet": 25000,
        "Headphones": 3000
    },
    "Fashion": {
        "Shoes": 2500,
        "Shirt": 1000,
        "Jeans": 2000,
        "Jacket": 3500
    },
    "Grocery": {
        "Rice": 800,
        "Wheat": 600,
        "Oil": 1200,
        "Sugar": 500
    }
}

# Generate records
records = []
start_date = datetime(2025, 1, 1)

for i in range(500):
    order_id = 1001 + i
    customer = random.choice(customers)
    city = random.choice(cities)

    category = random.choice(list(products.keys()))
    product = random.choice(list(products[category].keys()))

    price = products[category][product]
    quantity = random.randint(1, 10)
    sales = quantity * price

    order_date = (start_date + timedelta(days=i)).strftime("%Y-%m-%d")

    records.append([
        order_id,
        customer,
        city,
        category,
        product,
        quantity,
        price,
        sales,
        order_date
    ])

# Create DataFrame
df = pd.DataFrame(records, columns=[
    "Order_ID",
    "Customer_Name",
    "City",
    "Category",
    "Product",
    "Quantity",
    "Price",
    "Sales",
    "Order_Date"
])

# Save CSV
df.to_csv("sales_data_500.csv", index=False)

print("CSV file generated successfully: sales_data_500.csv")
print(df.head())