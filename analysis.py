import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:/Users/pulig/OneDrive/Desktop/FUTURE_DS_01/sales_data.csv")

df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month'] = df['Order_Date'].dt.to_period('M')

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order_ID'].nunique()

print("===== KPI SUMMARY =====")
print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Total Orders:", total_orders)

monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure()
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_trend.png")
plt.show()

top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(5)

print("\nTop Products:\n", top_products)

plt.figure()
top_products.plot(kind='bar')
plt.title("Top 5 Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

category_sales = df.groupby('Category')['Sales'].sum()

print("\nCategory Sales:\n", category_sales)

plt.figure()
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("category.png")
plt.show()

region_sales = df.groupby('Region')['Sales'].sum()

print("\nRegion Sales:\n", region_sales)

plt.figure()
region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("region.png")
plt.show()

df['Profit_Margin'] = df['Profit'] / df['Sales']

low_profit = df[df['Profit_Margin'] < 0.2]

print("\nLow Profit Products:\n", low_profit[['Product', 'Profit_Margin']])
