
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

data = []

for i in range(n):
    product, category, quantity, price = input().split()
    data.append([product, category, int(quantity), float(price)])

df = pd.DataFrame(
    data,
    columns=["Product", "Category", "Quantity", "Price"]
)

# Calculate revenue for each record
df["Revenue"] = df["Quantity"] * df["Price"]

# Display total revenue
print(f"Total Revenue: {df['Revenue'].sum():.2f}")

# Calculate total revenue for each product
product_revenue = (
    df.groupby("Product")["Revenue"]
    .sum()
    .reset_index()
    .sort_values(
        by=["Revenue", "Product"],
        ascending=[False, True]
    )
)

top_product = product_revenue.iloc[0]

print("Top Product:", top_product["Product"])
print(f"Highest Product Revenue: {top_product['Revenue']:.2f}")

# Category-wise revenue in alphabetical order
category_report = (
    df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Category")
)

print("Category-wise Revenue:")
for _, row in category_report.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

# Save category report
category_report.to_csv("category_report.csv", index=False)

# Create and save Seaborn bar chart
plt.figure()
sns.barplot(data=category_report, x="Category", y="Revenue")
plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()

print("Files created successfully!")
