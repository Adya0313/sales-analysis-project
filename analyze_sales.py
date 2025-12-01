import pandas as pd

# Load the CSV file
df = pd.read_csv("sales.csv")

# Calculate total revenue for each row
df["Total"] = df["Quantity"] * df["Price"]

# Total sales
total_sales = df["Total"].sum()

# Best-selling product by revenue
product_sales = df.groupby("Product")["Total"].sum()
best_product = product_sales.idxmax()
best_product_sales = product_sales.max()

print("===== SALES REPORT =====")
print(f"Total Sales: ₹{total_sales}")
print(f"Best Selling Product: {best_product} (₹{best_product_sales})")
