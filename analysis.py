import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# Load CSV File
# ==========================

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "smartphones.csv")

df = pd.read_csv(csv_path)

print("SMARTPHONE MARKET ANALYSIS")
print("=" * 40)

# ==========================
# Basic Analysis
# ==========================

print("Average Price:", round(df["Price"].mean(), 2))
print("Highest Price:", df["Price"].max())
print("Lowest Price:", df["Price"].min())

print("Average Rating:", round(df["Rating"].mean(), 2))
print("Highest Sales:", df["Sales"].max())

# ==========================
# Best Selling Smartphone
# ==========================

best_phone = df.loc[df["Sales"].idxmax()]

print("\nBest Selling Smartphone:")
print(best_phone["Brand"], best_phone["Model"])

# ==========================
# Highest Rated Smartphone
# ==========================

top_rated = df.loc[df["Rating"].idxmax()]

print("\nHighest Rated Smartphone:")
print(top_rated["Brand"], top_rated["Model"])

# ==========================
# Value for Money Analysis
# ==========================

df["ValueScore"] = (df["Rating"] * 1000) / (df["Price"] / 1000)

best_value = df.loc[df["ValueScore"].idxmax()]

print("\nBest Value for Money Smartphone:")
print(best_value["Brand"], best_value["Model"])

# ==========================
# Bar Chart
# ==========================

plt.figure(figsize=(10, 5))

plt.bar(df["Brand"], df["Sales"])

plt.title("Sales by Smartphone Brand")
plt.xlabel("Brand")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig(os.path.join(script_dir, "sales_chart.png"))

print("\nSales Chart Saved!")

# ==========================
# Scatter Plot
# ==========================

plt.figure(figsize=(8, 5))

plt.scatter(df["Price"], df["Sales"])

plt.title("Price vs Sales")
plt.xlabel("Price")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig(os.path.join(script_dir, "price_vs_sales.png"))

print("Scatter Plot Saved!")

# ==========================
# Heatmap
# ==========================

plt.figure(figsize=(8, 5))

corr = df.corr(numeric_only=True)

sns.heatmap(corr, annot=True)

plt.title("Smartphone Correlation Heatmap")

plt.tight_layout()

plt.savefig(os.path.join(script_dir, "heatmap.png"))

print("Heatmap Saved!")

# ==========================
# Report Generation
# ==========================

report_path = os.path.join(script_dir, "report.txt")

with open(report_path, "w") as file:

    file.write("SMARTPHONE MARKET ANALYSIS REPORT\n")
    file.write("=" * 40 + "\n\n")

    file.write(f"Average Price: {round(df['Price'].mean(), 2)}\n")
    file.write(f"Highest Price: {df['Price'].max()}\n")
    file.write(f"Lowest Price: {df['Price'].min()}\n")
    file.write(f"Average Rating: {round(df['Rating'].mean(), 2)}\n")
    file.write(f"Highest Sales: {df['Sales'].max()}\n\n")

    file.write(
        f"Best Selling Smartphone: {best_phone['Brand']} {best_phone['Model']}\n"
    )

    file.write(
        f"Highest Rated Smartphone: {top_rated['Brand']} {top_rated['Model']}\n"
    )

    file.write(
        f"Best Value Smartphone: {best_value['Brand']} {best_value['Model']}\n"
    )

print("Report Generated Successfully!")

print("\nPROJECT COMPLETED SUCCESSFULLY!")