
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

data = []

for i in range(n):
    label, sales = input().split()
    data.append([label, float(sales)])

df = pd.DataFrame(data, columns=["Label", "Sales"])

# Matplotlib line chart
plt.figure()
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_line.png")
plt.close()

# Seaborn bar chart
plt.figure()
sns.barplot(data=df, x="Label", y="Sales", order=df["Label"].tolist())
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_bar.png")
plt.close()

total = df["Sales"].sum()
highest = df["Sales"].idxmax()

print(f"Total Sales: {total:.2f}")
print(f"Highest Sales Label: {df.loc[highest, 'Label']}")
print(f"Highest Sales Value: {df.loc[highest, 'Sales']:.2f}")
