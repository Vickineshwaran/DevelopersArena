import pandas as pd
df = pd.read_csv("sales_data.csv")
df.head()
df.shape
df.columns
df.info()
df.isnull()
df.fillna(0)
df.drop_duplicates()
df['Total_Sales'].mean()
import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

# Show first 5 rows
print(df.head())

# Shape of dataset
print("Rows & Columns:", df.shape)

# Column names
print("Columns:", df.columns)

# Dataset info
print(df.info())
# Check missing values
print(df.isnull().sum())

# Fill missing values with 0
df.fillna(0, inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)
# Total sales
total_sales = df['Total_Sales'].sum()

# Average sales
average_sales = df['Total_Sales'].mean()

# Maximum sale
max_sales = df['Total_Sales'].max()

# Best-selling product
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

print(f"Total Sales: ₹{total_sales:,.2f}")
print(f"Average Sales: ₹{average_sales:,.2f}")
print(f"Maximum Sale: ₹{max_sales:,.2f}")
print(f"Best Selling Product: {best_product}")
