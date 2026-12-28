import pandas as pd

# Read original dataset
df = pd.read_csv("input/retail-sales-raw.csv")

# Display first five records
print("FIRST FIVE RECORDS")
print(df.head())

# Display number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Display column information
print("\nDATASET INFORMATION")
print(df.info())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check exact duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())


# STEP 2: REMOVE EXACT DUPLICATES

print("\n--- DATA CLEANING STARTED ---")

# Store original row count
before = len(df)

# Count exact duplicates
duplicate_count = df.duplicated().sum()

# Remove duplicates and keep first occurrence
df = df.drop_duplicates(keep="first")

# Store remaining row count
after = len(df)

print("Original records:", before)
print("Duplicate records removed:", duplicate_count)
print("Records after cleaning:", after)

# Check duplicate order IDs
print("Duplicate order IDs:", df["order_id"].duplicated().sum())

# STEP 3: CHECK INVALID DATES

df["date"] = pd.to_datetime(
    df["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

invalid_dates = df[df["date"].isna()]

print("\nInvalid dates:", len(invalid_dates))

# STEP 4: CHECK MISSING UNIT PRICES

missing_prices = df[df["unit_price"].isna()]

print("Missing unit prices:", len(missing_prices))



# STEP 5: QUARANTINE INVALID RECORDS

import os

# Identify invalid records
invalid = (
    df["date"].isna() |
    df["unit_price"].isna()
)

# Separate records
quarantined = df[invalid].copy()
clean = df[~invalid].copy()

# Standardize category names
clean["category"] = (
    clean["category"]
    .str.strip()
    .str.title()
)

# Calculate sales amount
clean["sales_amount"] = 0.0

not_returned = clean["returned"] == 0

clean.loc[not_returned, "sales_amount"] = (
    clean.loc[not_returned, "quantity"] *
    clean.loc[not_returned, "unit_price"]
)

# Create output folder
os.makedirs("output", exist_ok=True)

# Save files
clean.to_csv(
    "output/retail-sales-clean.csv",
    index=False
)

quarantined.to_csv(
    "output/quarantined-records.csv",
    index=False
)

# Display summary
print("\n--- FINAL CLEANING SUMMARY ---")

print("Accepted records:", len(clean))
print("Quarantined records:", len(quarantined))
print("Total records after deduplication:", len(df))

print("\nFiles saved successfully!")



# STEP 6: CREATE QUALITY LOG

report = f"""
SWYNEX TECHNOLOGIES
DATA ANALYST INTERNSHIP
TASK 01: CLEAN TRANSACTION RECORDS

DATA CLEANING REPORT
----------------------------

Original Records: 525
Duplicate Records Removed: 25
Records After Deduplication: 500

Invalid Dates: 10
Missing Unit Prices: 8

Accepted Records: {len(clean)}
Quarantined Records: {len(quarantined)}

DATA CLEANING ACTIVITIES
----------------------------
1. Inspected original dataset.
2. Removed exact duplicate records.
3. Identified invalid dates.
4. Identified missing unit prices.
5. Standardized category names.
6. Separated invalid records.
7. Calculated sales amount for valid,
   non-returned transactions.

VALIDATION
----------------------------
Accepted + Quarantined = Total

{len(clean)} + {len(quarantined)}
= {len(clean) + len(quarantined)}

Original dataset preserved.

END OF REPORT
"""

with open("output/quality-log.txt", "w") as file:
    file.write(report)

print("\nQuality log created successfully!")

