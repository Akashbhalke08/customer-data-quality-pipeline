import pandas as pd
import re

# Read raw data
df = pd.read_csv("data/raw/customers_raw.csv")

# Remove duplicates
df = df.drop_duplicates(subset=["customer_id"], keep="first")

# Email validation
def is_valid_email(email):
    if pd.isna(email):
        return False
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return bool(re.match(pattern, str(email)))

# Phone validation
def is_valid_phone(phone):
    phone = str(phone)
    return phone.isdigit() and len(phone) == 10

# Create validation columns
df["email_valid"] = df["email"].apply(is_valid_email)
df["phone_valid"] = df["phone"].apply(is_valid_phone)

# Handle null values
df["name"] = df["name"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")

# Save cleaned data
df.to_csv("data/cleaned/customers_cleaned.csv", index=False)

print("✅ Cleaned data generated successfully!")
print(df.head())