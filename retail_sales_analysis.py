import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("retail_sales_dataset.csv")

# 2. Inspect and clean data
print("Dataset Shape:", df.shape)
print("Missing Values:\n", df.isnull().sum())
df.drop_duplicates(inplace=True)

# 3. Key Performance Metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
profit_margin = (total_profit / total_sales) * 100

print(f"Total Revenue: ${total_sales:,.2f}")
print(f"Total Profit:  ${total_profit:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")

# 4. Category-wise Performance Analysis
category_summary = df.groupby("Category")[["Sales", "Profit", "Quantity"]].sum().sort_values(by="Sales", ascending=False)
print("\nCategory Summary:\n", category_summary)

# 5. Regional Sales Analysis
region_summary = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\nRegional Sales:\n", region_summary)

# 6. Discount Impact on Profit
discount_summary = df.groupby("Discount_Pct")["Profit"].mean()
print("\nAverage Profit by Discount %:\n", discount_summary)

# 7. Generate Visualization
category_summary[["Sales", "Profit"]].plot(kind="bar", figsize=(8, 5), color=["#1f4e78", "#2e8b57"])
plt.title("Sales and Profit by Product Category")
plt.ylabel("Amount ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("category_performance.png")
plt.show()
