import pandas as pd

# Read CSV
df = pd.read_csv("data/raw/customers_raw.csv")

print("===== Before Handling Nulls =====")
print(df[["name", "city"]])

# Fill missing values
df["name"] = df["name"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")

print("\n===== After Handling Nulls =====")
print(df[["name", "city"]])