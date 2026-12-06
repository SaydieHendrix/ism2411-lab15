
import pandas as pd

# ===========================================================
# Exercise 1: Revenue by region
# Business Question: Which Region brings the most revnue?
# ===========================================================

df = pd.read_csv("data/clean_sales.csv", parse_dates = ["order_date"])

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month

print(df["order_date"].dt.month)

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))

by_region = (df.groupby("region")["revenue"].sum().reset_index()
               .sort_values("revenue", ascending=False))


import matplotlib.pyplot as plt

# South had the highest revenue at $610.185.68

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#08E8A9")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

df["month"] = df["order_date"].dt.month

# ==================================================================
# Exercise 2: Monthly revenue trend
# Business question: Which Month has the highest revenue, and how does it compare to the average?
# ==================================================================

monthly = df.groupby('month')['revenue'].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"],
monthly['revenue'],
marker = 'o',
linewidth=2,
color='#60a5fa')

plt.xticks(range(1,13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()


monthly = df.groupby('month')['revenue'].sum().reset_index()

avg = monthly ["revenue"].mean()
peak = monthly.loc[monthly["revenue"].idxmax()]
pct = (peak["revenue"] - avg) / avg * 100
print(f"Month {int(peak['month'])} was the peak at ${peak['revenue']:,.2f}, {pct:.1f}% above monthly average.")

# Month 12 was the peak at $200,429.03, 25.9 % above the monthly average.

# ===========================================================================
# Exercsie 3: Order size distibution
# Business question: How big is a regular order, and are a few huge orders skewing the average.
# ===========================================================================

plt.figure(figsize=(10,5))
plt.hist(df["revenue"], bins=20, color="#f59e0b", edgecolor="white")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())

# The distribution is skewed right si a few very large orders put the mean above the median.
# An analyst should use the median to describe a typical order.

# ================================================================
# Exercise 4: Revenue by product category
# Business question: Which product catergory brings in the most revenue?
# ================================================================

# Chart choice: a horizasontal bard chart, since I am comparing totals across named catergories and the long names are easier to read on the side.

by_category = (df.groupby("product_category")["revenue"].sum().reset_index().sort_values("revenue"))

plt.figure(figsize=(10,5))
plt.barh(by_category["product_category"], by_category["revenue"], color="#8b5cf6")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

top_cat = by_category.iloc[-1]
print(f"{top_cat['product_category']} had the highest revenue at ${top_cat['revenue']:,.2f}.")

# =========================================================
# Exercise 5: Seaborn version of Q3 
# Business question: How is order size distributed, with a smooth desity cruve added?
# =========================================================

import seaborn as sns

plt.figure(figsize=(10,5))
sns.histplot(df["revenue"], bins=20, kde=True, color="#f59e0b")
plt.title("Distribution of Order Size (Seaborn)")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_seaborn.png", dpi=150)
plt.show()

# Difference: adding kde=True created a smooth density curve in one argument
# Verses in matplolib that would take an extra code.

# ===================================================================
# Exercise 6: Multpiple aggregations
# Business question: Which region has the most orders, and whihc has the highest average order values?
# ===================================================================

region_stats = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_stats["avg_order_value"] = region_stats["total_revenue"] / region_stats["order_count"]

print(region_stats.to_string())

# South has most orders (1,465),
# North has the highest average order value ($459.07)


# ===================================================
# Reflection
# ===================================================

# 1. 
# Q1 (bar chart): Yes, someone could see in 10 secodns that Sout his the top region, becasue the bars are sorted high to low.
# Q2 (line chart): Yes, the peak in december stands out and all 12 months are labels.
# Q3 (histogram): No, the pile of small orders is visible , but nothing on the chart shows the mean or median. I could fix it by adding vertical lines for each.
# Q4 (catergory bar chart): Yes, electronics is clearly the longest bar. 

# 2. South drove $610,185.68 in revenue, whih is 28.6% above the average region ($474,613).
# Decmeber had $200,429.03 in revenue, which os 25.9% above the monthly average. 
# The median order is $145, while the mean is $412.76, about 185% above the median.

# 3. The hardest part was definetly fixing small typos or errors (I missed a lot of commass and misspelled a couple things) that kepts the code from running properly. 
# I also had trouble keeping the bar chart and line chart on speerate igures, which needed plt.figure() before each. 