import pandas as pd

df = pd.read_csv(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\data\superstore.csv",
    encoding="latin1"
)

print("原始数据：")
print(df.shape)

# 删除重复值
df = df.drop_duplicates()

# 查看空值
print("\n空值统计：")
print(df.isnull().sum())

print("\n清洗后数据：")
print(df.shape)