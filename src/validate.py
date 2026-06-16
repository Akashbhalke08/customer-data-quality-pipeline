import pandas as pd
import re

def is_valid_email(email):
    """
    Returns True if email format is valid, otherwise False.
    """
    if pd.isna(email):
        return False

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return bool(re.match(pattern, str(email)))


def is_valid_phone(phone):
    """
    Returns True if phone contains exactly 10 digits.
    """
    phone = str(phone)
    return phone.isdigit() and len(phone) == 10