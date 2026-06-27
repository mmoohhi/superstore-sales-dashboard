import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── Load data ──────────────────────────────────────
df = pd.read_csv(r"C:\data anaylst first project\first project dataset\Sample - Superstore.csv", encoding="latin-1")

print("Shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nColumns:", df.columns.tolist())

# ── Clean data ─────────────────────────────────────
df.drop_duplicates(inplace=True)
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"]  = pd.to_datetime(df["Ship Date"])
df["Year"]       = df["Order Date"].dt.year
df["Month"]      = df["Order Date"].dt.month

# ── Analysis 1: Sales by Category ─────────────────
cat_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("\nSales by Category:\n", cat_sales)

plt.figure(figsize=(7, 4))
cat_sales.plot(kind="bar", color=["#4A90D9", "#E87040", "#4CAF50"])
plt.title("Sales by Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

# ── Analysis 2: Monthly Sales Trend ───────────────
monthly = df.groupby(["Year", "Month"])["Sales"].sum().reset_index()
monthly["Period"] = monthly["Year"].astype(str) + "-" + monthly["Month"].astype(str).str.zfill(2)

plt.figure(figsize=(12, 4))
plt.plot(monthly["Period"], monthly["Sales"], marker="o", color="#4A90D9")
plt.title("Monthly Sales Trend")
plt.ylabel("Sales")
plt.xticks(rotation=45, ha="right", fontsize=8)
plt.tight_layout()
plt.savefig("monthly_trend.png")
plt.show()

# ── Analysis 3: Top 10 Products by Profit ─────────
top_products = df.groupby("Product Name")["Profit"].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products by Profit:\n", top_products)

plt.figure(figsize=(8, 5))
top_products.plot(kind="barh", color="#4CAF50")
plt.title("Top 10 Products by Profit")
plt.xlabel("Total Profit")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

# ── Analysis 4: Region-wise Sales ─────────────────
region_sales = df.groupby("Region")[["Sales", "Profit"]].sum()
print("\nRegion-wise Sales & Profit:\n", region_sales)

region_sales.plot(kind="bar", figsize=(7, 4))
plt.title("Region-wise Sales vs Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("region_sales.png")
plt.show()

# ── Export cleaned data for Power BI ──────────────
df.to_csv("superstore_cleaned.csv", index=False)
print("\n✓ Cleaned file saved: superstore_cleaned.csv")
print("✓ Charts saved as PNG files")
print("\nReady to import in Power BI!")