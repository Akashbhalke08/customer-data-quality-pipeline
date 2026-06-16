import pandas as pd
import re

# Read raw data
df = pd.read_csv("data/raw/customers_raw.csv")

# Total records
total_records = len(df)

# Duplicate records
duplicate_count = df.duplicated(subset=["customer_id"]).sum()

# Invalid email count
def is_valid_email(email):
    if pd.isna(email):
        return False

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return bool(re.match(pattern, str(email)))

invalid_email_count = (~df["email"].apply(is_valid_email)).sum()

# Missing name count
missing_name_count = df["name"].isna().sum()

# Create summary report
report = pd.DataFrame({
    "Metric": [
        "Total Records",
        "Duplicate Records",
        "Invalid Emails",
        "Missing Names"
    ],
    "Count": [
        total_records,
        duplicate_count,
        invalid_email_count,
        missing_name_count
    ]
})

# Save report
report.to_csv("data/reports/reconciliation_report.csv", index=False)

print(report)
print("\n✅ Reconciliation report created successfully!")