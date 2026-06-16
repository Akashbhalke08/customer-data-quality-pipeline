import pandas as pd
import re

# Read CSV
df = pd.read_csv("data/raw/customers_raw.csv")

# Function to validate email
def is_valid_email(email):
    if pd.isna(email):
        return False

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return bool(re.match(pattern, str(email)))

# Create a new column
df["email_valid"] = df["email"].apply(is_valid_email)

# Show only email and validation result
print(df[["email", "email_valid"]])