import pandas as pd

# Read CSV
df = pd.read_csv("data/raw/customers_raw.csv")

# Function to validate phone number
def is_valid_phone(phone):
    phone = str(phone)
    return phone.isdigit() and len(phone) == 10

# Create validation column
df["phone_valid"] = df["phone"].apply(is_valid_phone)

# Show result
print(df[["phone", "phone_valid"]])