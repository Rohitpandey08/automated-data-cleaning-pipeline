import pandas as pd
from pathlib import Path

# -----------------------------
# Base directories
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input_data"
OUTPUT_DIR = BASE_DIR / "output_data"
OUTPUT_DIR.mkdir(exist_ok=True)

# -----------------------------
# Column mapping (aliases → standard names)
# -----------------------------
COLUMN_MAPPING = {
    "orderid": "order_id",
    "order_id": "order_id",
    "id": "order_id",

    "cust_name": "customer_name",
    "customer": "customer_name",
    "customer_name": "customer_name",

    "item": "product",
    "product": "product",

    "amount": "sales_amount",
    "sales": "sales_amount",
    "sales_amount": "sales_amount",

    "date": "order_date",
    "order_date": "order_date",

    "area": "region",
    "region": "region"
}

# -----------------------------
# Required columns after mapping
# -----------------------------
REQUIRED_COLUMNS = {
    "order_id",
    "customer_name",
    "product",
    "sales_amount",
    "order_date",
    "region"
}

# -----------------------------
# Process all Excel & CSV files
# -----------------------------
files = list(INPUT_DIR.glob("*.xlsx")) + list(INPUT_DIR.glob("*.csv"))

for file in files:
    print(f"\nProcessing: {file.name}")

    # ---- READ STEP ----
    if file.suffix == ".xlsx":
        df = pd.read_excel(file)
    elif file.suffix == ".csv":
        df = pd.read_csv(file)
    else:
        print(f"Skipping unsupported file: {file.name}")
        continue

    # ---- COLUMN NORMALIZATION ----
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # ---- COLUMN MAPPING ----
    df = df.rename(columns=COLUMN_MAPPING)

    # ---- SCHEMA VALIDATION ----
    missing_cols = REQUIRED_COLUMNS - set(df.columns)
    if missing_cols:
        raise ValueError(
            f"{file.name} is missing required columns: {missing_cols}"
        )

    # ---- REMOVE FULLY EMPTY ROWS ----
    df = df.dropna(how="all")

    # ---- CLEAN TEXT COLUMNS ----
    text_cols = ["customer_name", "product", "region"]
    for col in text_cols:
        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
            .str.title()
        )

    # ---- CLEAN SALES AMOUNT ----
    df["sales_amount"] = (
        df["sales_amount"]
        .astype(str)
        .str.replace("₹", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    df["sales_amount"] = pd.to_numeric(
        df["sales_amount"], errors="coerce"
    )

    # ---- CLEAN ORDER DATE ----
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce",
        dayfirst=True
    )

    # ---- REMOVE DUPLICATES ----
    df = df.drop_duplicates(subset=["order_id"])

    # ---- WRITE CLEAN FILE ----
    output_file = OUTPUT_DIR / f"clean_{file.stem}.xlsx"
    df.to_excel(output_file, index=False)

    print(f"Saved: {output_file.name}")

print("\n✅ Data cleaning completed for all files.")
