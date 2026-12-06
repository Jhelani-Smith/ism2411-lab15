
# ==========================================
# ISM2411 Lab 15
# Exercise 1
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
