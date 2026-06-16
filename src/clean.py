import pandas as pd

# Import reusable validation functions
from validate import is_valid_email, is_valid_phone

# Step 1: Read raw data
df = pd.read_csv("data/raw/customers_raw.csv")

print("===== ETL PIPELINE STARTED =====")
print(f"Records received: {len(df)}")

# Step 2: Remove duplicates
df = df.drop_duplicates(subset=["customer_id"], keep="first")

# Step 3: Validate email and phone
df["email_valid"] = df["email"].apply(is_valid_email)
df["phone_valid"] = df["phone"].apply(is_valid_phone)

# Step 4: Handle missing values
df["name"] = df["name"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")

# Step 5: Save cleaned data
df.to_csv("data/cleaned/customers_cleaned.csv", index=False)

print(f"Records after cleaning: {len(df)}")
print("✅ ETL Pipeline completed successfully!")