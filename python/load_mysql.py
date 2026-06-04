import pandas as pd

df = pd.read_csv(
    r"C:\Users\Administrator\Desktop\EcommerceAnalysis\data\superstore.csv",
    encoding="latin1"
)

print(df.head())
print(df.columns)