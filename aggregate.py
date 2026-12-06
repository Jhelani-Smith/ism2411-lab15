# Reflection 1:
# They could.

# Reflection 2:
# South generated the most revenue at $610,185.68, and December
# had the highest monthly revenue at $200,429.03.

# Reflection 3:
# n/a






import pandas as pd
import matplotlib.pyplot as plt

import seaborn as sns

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns





# ==========================================
# ISM2411 Lab 15
# Exercise 1
# ==========================================

# ==========================================
# Exercise 1: Revenue by Region
# ==========================================
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")

region_revenue = df.groupby("region")["revenue"].sum().reset_index()

region_revenue = region_revenue.sort_values(
    by="revenue", ascending=False
)

print("Exercise 1: Revenue by Region")
print(region_revenue)

plt.figure(figsize=(9, 5))
plt.bar(
    region_revenue["region"],
    region_revenue["revenue"],
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

top_region = region_revenue.iloc[0]

print(
    f"{top_region['region']} generated the highest revenue "
    f"at ${top_region['revenue']:,.2f}."
)
#The top region is South at 610185.68



# ==========================================
# Exercise 2: Monthly Revenue Trend
# ==========================================

# ==========================================
# Exercise 2: Monthly Revenue
# ==========================================


df["order_date"] = pd.to_datetime(df["order_date"])


df["month"] = df["order_date"].dt.month


monthly_revenue = df.groupby("month")["revenue"].sum()


monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

print("\nExercise 2: Monthly Revenue")
print(monthly_revenue)

average_revenue = monthly_revenue.mean()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()

percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue
) * 100

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="darkgreen"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")

plt.xticks(range(1, 13))

plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")
plt.show()

print(
    f"Month {peak_month} had the highest revenue, "
    f"which was {percentage_above_average:.2f}% above average."
)

# The peak month is December and it is 25.88% over the average


# ==========================================
# Exercise 3
# ==========================================

# ==========================================
# Exercise 3: Order Size Distribution
# ==========================================

median_revenue = df["revenue"].median()
mean_revenue = df["revenue"].mean()

print("\nExercise 3: Order Size Distribution")
print(f"Median order size: ${median_revenue:,.2f}")
print(f"Mean order size: ${mean_revenue:,.2f}")

skewness = df["revenue"].skew()

plt.figure(figsize=(9, 5))

plt.hist(
    df["revenue"],
    bins=20,
    color="cornflowerblue",
    edgecolor="black"
)

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

if skewness > 0.5:
    print(
        "The distribution is right-skewed. The median is more "
        "representative because unusually large orders can pull "
        "the mean upward."
    )
elif skewness < -0.5:
    print(
        "The distribution is left-skewed. The median is more "
        "representative because unusually small orders can pull "
        "the mean downward."
    )
else:
    print(
        "The distribution is approximately symmetric. "
        "The mean and median are both useful measures."
    )
#The distribution is right skewed so median is better for accuarcy because outlier numbers
#affect the mean more


# ==========================================
# Exercise 4
# ==========================================

# ==========================================
# Exercise 4: Custom Business Question
# ==========================================

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
)

category_revenue = category_revenue.sort_values(
    by="revenue",
    ascending=False
)

print("\nExercise 4: Revenue by Product Category")
print(category_revenue)


plt.figure(figsize=(10, 5))

plt.bar(
    category_revenue["product_category"],
    category_revenue["revenue"],
    color="darkorange"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")

plt.xticks(rotation=30, ha="right")

plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

top_category = category_revenue.iloc[0]

print(
    f"{top_category['product_category']} generated the most "
    f"revenue at ${top_category['revenue']:,.2f}."
)
# I think that knowing which total revenue each product type brings is highest is
#helpful for a manager to know. The bar graph easily shows that it is electronics.

# ==========================================
# Exercise 5
# ==========================================

# ==========================================
# Exercise 5: Seaborn Chart
# ==========================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="steelblue",
    errorbar=None
)

plt.title("Revenue by Region - Seaborn")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Seaborn provides built-in styling, while Matplotlib requires more manual formatting.

# ==========================================
# Exercise 6
# ==========================================

regional_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "count")
    )
    .reset_index()
)

regional_summary["average_order_value"] = (
    regional_summary["total_revenue"] / regional_summary["order_count"]
)

print("\nExercise 6: Regional Revenue and Order Summary")
print(regional_summary)

most_orders = regional_summary.loc[
    regional_summary["order_count"].idxmax()
]

highest_average = regional_summary.loc[
    regional_summary["average_order_value"].idxmax()
]

print(
    f"Most orders: {most_orders['region']} "
    f"({most_orders['order_count']} orders)"
)

print(
    f"Highest average order value: {highest_average['region']} "
    f"(${highest_average['average_order_value']:,.2f})"
)

# South has the most orders and North has the highest average order value

