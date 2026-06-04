import pandas as pd
import pymysql

# 读取CSV
df = pd.read_csv(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\data\superstore.csv",
    encoding="latin1"
)

# 日期转换
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# 数据库连接
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="Xfy2004",
    database="ecommerce_analysis"
)

cursor = conn.cursor()

# 插入数据
sql = """
INSERT INTO orders VALUES (
%s,%s,%s,%s,%s,
%s,%s,%s,
%s,%s,%s,%s,
%s,%s,%s,%s,%s,
%s,%s,%s,%s
)
"""

for _, row in df.iterrows():

    cursor.execute(sql, (
        int(row["Row ID"]),
        row["Order ID"],
        row["Order Date"].date(),
        row["Ship Date"].date(),
        row["Ship Mode"],

        row["Customer ID"],
        row["Customer Name"],
        row["Segment"],

        row["Country"],
        row["City"],
        row["State"],
        str(row["Postal Code"]),

        row["Region"],

        row["Product ID"],

        row["Category"],
        row["Sub-Category"],

        row["Product Name"],

        float(row["Sales"]),
        int(row["Quantity"]),
        float(row["Discount"]),
        float(row["Profit"])
    ))

conn.commit()

print("数据导入成功")

conn.close()