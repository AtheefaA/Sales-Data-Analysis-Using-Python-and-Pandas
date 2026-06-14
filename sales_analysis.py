import pandas as pd

# Load the dataset
df = pd.read_csv("sales_data.csv")

# Display first 5 rows
print(df.head())

# Basic information
print("\nShape:", df.shape)
print("\nData Types:")
print(df.dtypes)

# Handle missing values
df = df.fillna({
    "Quantity": 0,
    "Price": 0,
    "Total_Sales": 0
})

# Remove duplicates
df = df.drop_duplicates()

# Calculate metrics
total_sales = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
highest_sale = df["Total_Sales"].max()
best_product = df.groupby("Product")["Total_Sales"].sum().idxmax()

# Report
print("\n===== SALES REPORT =====")
print(f"Total Revenue: ₹{total_sales:,.2f}")
print(f"Average Sale: ₹{average_sales:,.2f}")
print(f"Highest Sale: ₹{highest_sale:,.2f}")
print(f"Best Selling Product: {best_product}")
