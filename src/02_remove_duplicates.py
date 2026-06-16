import pandas as pd

# Step 1: Read the CSV file
df = pd.read_csv("data/raw/customers_raw.csv")

# Step 2: Count records before removing duplicates
print("Records before removing duplicates:", len(df))

# Step 3: Remove duplicate customer_id values
df = df.drop_duplicates(subset=["customer_id"], keep="first")

# Step 4: Count records after removing duplicates
print("Records after removing duplicates:", len(df))

# Step 5: Display the cleaned data
print(df)