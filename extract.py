import pdfplumber
import pandas as pd
import re

def extract_transactions(pdf_path):
    rows = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue

            lines = text.split("\n")

            for line in lines:
                # Match Date + Description + Type + Amount
                pattern = r"([A-Za-z]{3} \d{2}, \d{4}).*(DEBIT|CREDIT)\s*₹([\d,]+)"
                match = re.search(pattern, line)

                if match:
                    date = match.group(1)
                    type_ = match.group(2)
                    amount = int(match.group(3).replace(",", ""))

                    # Extract merchant name
                    merchant = line.split(type_)[0].strip()
                    merchant = merchant.replace(date, "").strip()
                    merchant = re.sub(r"\d.*", "", merchant).strip()

                    rows.append([date, merchant, type_, amount])

    df = pd.DataFrame(rows, columns=["Date", "Merchant", "Type", "Amount"])

    # Convert date
    df["Date"] = pd.to_datetime(df["Date"])

    return df


# ---------------- CATEGORY LOGIC ---------------- #

def categorize(row):
    m = row["Merchant"].lower()

    # Snacks / Tea / Pan shops
    if any(x in m for x in ["pan shop", "tea", "tiffin", "cafe", "snacks", "hotel", "bakery"]):
        return "Food & Snacks"

    # Travel
    if "apsrtc" in m or "rtc" in m:
        return "Travel"

    # Fuel / Pumps
    if "pump" in m:
        return "Fuel"

    # Recharges
    if "recharge" in m or "airtel" in m:
        return "Mobile Recharge"

    # Alcohol
    if "wine" in m or "wines" in m:
        return "Alcohol"

    # Shopping
    if any(x in m for x in ["mart", "store", "kirana"]):
        return "Shopping & Groceries"

    # Education / Books
    if "book" in m or "education" in m:
        return "Education"

    # Money received
    if row["Type"] == "CREDIT":
        return "Income"

    return "Others"


def clean_and_categorize(pdf_path):
    df = extract_transactions(pdf_path)
    df["Category"] = df.apply(categorize, axis=1)
    return df
