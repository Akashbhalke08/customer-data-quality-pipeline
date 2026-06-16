import pandas as pd

df = pd.read_csv("data/raw/customers_raw.csv")

print(df.head())
print("Total Records:", len(df))