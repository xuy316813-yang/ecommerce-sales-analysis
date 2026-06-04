import pandas as pd

df = pd.read_csv(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\data\superstore.csv",
    encoding="latin1"
)

print("\n销售额最高品类")

print(
    df.groupby("Category")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

print("\n利润最高品类")

print(
    df.groupby("Category")["Profit"]
      .sum()
      .sort_values(ascending=False)
)

print("\n地区销售额")

print(
    df.groupby("Region")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = (
    df.groupby(
        df["Order Date"].dt.to_period("M")
    )["Sales"]
    .sum()
)

print(monthly_sales)

top_products = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_products)