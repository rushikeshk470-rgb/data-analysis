import pandas as pd
import matplotlib.pyplot as plt

# 1. Load CSV
df = pd.read_csv("sales_data.csv")

print("📌 Original Data:")
print(df)

# 2. Data Cleaning
print("\n🧹 Cleaning Data...")
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# 3. Add Total Column
df["total"] = df["price"] * df["quantity"]

# 4. Summary Statistics
print("\n📊 Summary Statistics:")
print(df.describe())

# 5. Grouping (Category wise sales)
category_sales = df.groupby("category")["total"].sum()

print("\n💰 Sales by Category:")
print(category_sales)

# 6. Filtering (High value sales > 50000)
high_sales = df[df["total"] > 50000]

print("\n🔥 High Value Sales:")
print(high_sales)

# 7. Graph (Optional but recommended)
category_sales.plot(kind="bar", title="Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()