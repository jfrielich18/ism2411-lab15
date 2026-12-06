# Self Assesments
# 1. If someone saw each chart for 10 seconds, could they state the key finding?
#    Q1 and Q4 (sorted bars with dollar labels) yes, the biggest bar is the answer.
#    Q2 (line chart) mostly yes, the peak is easy to see, but I would add a label
#    on the peak point so the reader does not have to guess. Q3 (histogram) is the
#    hardest because a few large orders stretch the x-axis, so the chart title
#    alone does not say "right-skewed". A note on the chart would fix that.
#
# 2. Findings as numbers with context (the script prints these with the real values):
#    Q1: "[Top region] drove $[amount] in revenue" (Exercise 1 print)
#    Q2: "Month [X] was the peak at $[amount], [Y]% above the monthly average" (Exercise 2 print)
#    Q3: "The mean order was $[mean] and the median was $[median], so the data is
#        right-skewed" (Exercise 3 prints)



import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('charts', exist_ok=True)

df = pd.read_csv('data/clean_sales.csv')
print(df.head())
print("Shape:", df.shape)
print(df.isnull().sum())

# Notes on the data before I start:
#  - region has blank cells; groupby("region") skips them, so those orders are
#    left out of the region charts (but still count in the other charts)
#  - some orders have a negative revenue (returns), I kept them so the totals
#    are net revenue
#  - order_date is text, so I convert it to a real date in Exercise 2

print("---Exercise 1---")
# Q1: Revenue by region
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)
print(region_revenue)

plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="#2c3e50")
for i, v in enumerate(region_revenue["revenue"]):
    plt.text(i, v, f"${v:,.0f}", ha="center", va="bottom")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()

top_region = region_revenue.iloc[0]
print(f"Finding: {top_region['region']} was the top region with ${top_region['revenue']:,.2f} in revenue.")
# Finding: the sentence above prints the top region and its dollar amount

print("---Exercise 2---")
# Q2: Monthly revenue trend
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()
print(monthly)

plt.figure(figsize=(9, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#c0392b")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month (1 = January)")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]
avg_month = monthly["revenue"].mean()
pct_above = (peak["revenue"] / avg_month - 1) * 100
print(f"Finding: Month {int(peak['month'])} was the peak at ${peak['revenue']:,.2f}, "
      f"{pct_above:.1f}% above the monthly average of ${avg_month:,.2f}.")
# Finding: the sentence above prints the peak month and the percentage above average

print("---Exercise 3---")
# Q3: Order size distribution
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#16a085", edgecolor="white")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print("Median order size:", round(median_order, 2))
print("Mean order size:", round(mean_order, 2))
print("Skew:", round(df["revenue"].skew(), 2))
# Finding: if the mean is bigger than the median and the skew is positive, the
# distribution is right-skewed. A few very large orders pull the mean up, so an
# analyst should report the median as the "typical" order and use the mean when
# the question is about total revenue.

print("---Exercise 4---")
# Q4: My own business question
# Which product categories bring in the most revenue, and what share of the
# total does each one make up?
# Chart type: horizontal bar chart. I am comparing one number (revenue) across
# a handful of named categories, and bars sorted from biggest to smallest are
# easier to compare than a pie chart. Horizontal so the category names are readable.
category_revenue = df.groupby("product_category")["revenue"].sum().sort_values()
category_share = category_revenue / category_revenue.sum() * 100
print(category_revenue.sort_values(ascending=False))
print(category_share.sort_values(ascending=False).round(1))

plt.figure(figsize=(9, 5))
plt.barh(category_revenue.index, category_revenue.values, color="#8e44ad")
for i, v in enumerate(category_revenue.values):
    plt.text(v, i, f" ${v:,.0f} ({category_share.iloc[i]:.1f}%)", va="center")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.xlim(0, category_revenue.max() * 1.25)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()

top_cat = category_revenue.idxmax()
print(f"Finding: {top_cat} drove ${category_revenue.max():,.2f}, "
      f"which is {category_share.max():.1f}% of total revenue.")
# Finding: the sentence above prints the top category with its dollar amount and share

print("---Exercise 5---")
# Seaborn version of Q1 (it replaces the matplotlib Q1 chart and uses the same file name)
plt.figure(figsize=(8, 5))
ax = sns.barplot(data=region_revenue, x="region", y="revenue", color="#2c3e50")
for p in ax.patches:
    ax.annotate(f"${p.get_height():,.0f}", (p.get_x() + p.get_width() / 2, p.get_height()),
                ha="center", va="bottom")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()
# Difference I observed: seaborn takes the DataFrame and column names directly
# (x="region", y="revenue"), so I did not have to pull out each column myself,
# and it adds the clean grid/axis style by default with less code than matplotlib.

print("---Exercise 6---")
# Multiple aggregations in one call
region_summary = df.groupby("region").agg(total_revenue=("revenue", "sum"),
                                          order_count=("order_id", "count"))
region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print(region_summary)
print("Most orders:", region_summary["order_count"].idxmax(), "with", region_summary["order_count"].max())
print("Highest average order value:", region_summary["avg_order_value"].idxmax(),
      "at $", round(region_summary["avg_order_value"].max(), 2))
# Answer: the region with the most orders is printed on the "Most orders" line
# and the region with the highest average order value is on the line below it.
# They can be different regions, which means a region can win on volume but not on spend per order.

print("---Exercise 7---")
# Section comment blocks are above each chart block (Exercise 1 through Exercise 6),
# since I am working in a .py file.
print("Lab complete. Charts saved to charts/")