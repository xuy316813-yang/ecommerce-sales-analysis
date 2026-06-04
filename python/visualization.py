import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\data\superstore.csv",
    encoding="latin1"
)

sales = df.groupby("Category")["Sales"].sum()

sales.plot(kind="bar")

plt.title("Sales by Category")

plt.tight_layout()

plt.savefig(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\images\sales_by_category.png"
)

plt.show()

profit = df.groupby("Category")["Profit"].sum()

profit.plot(kind="bar")

plt.title("Profit by Category")

plt.tight_layout()

plt.savefig(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\images\profit_by_category.png"
)

plt.show()

region = df.groupby("Region")["Sales"].sum()

region.plot(kind="bar")

plt.title("Sales by Region")

plt.tight_layout()

plt.savefig(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\images\sales_by_region.png"
)

plt.show()

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))
      ["Sales"]
      .sum()
)

monthly_sales.plot()

plt.title("Monthly Sales Trend")

plt.tight_layout()

plt.savefig(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\images\monthly_sales.png"
)

plt.show()