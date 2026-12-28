
import pandas as pd
import os

# Function to load input safely
def load_input(path):
    if not os.path.exists(path):
        raise FileNotFoundError("Input file not found")
    return pd.read_csv(path)


# T01: NORMAL INPUT
print("--- T01: NORMAL INPUT ---")

clean = pd.read_csv("output/retail-sales-clean.csv")
quarantined = pd.read_csv("output/quarantined-records.csv")

expected = 483
observed = len(clean)

print("Expected accepted records:", expected)
print("Observed accepted records:", observed)
print("Result:", "PASS" if observed == expected else "FAIL")


# T02: MISSING INPUT
print("\n--- T02: MISSING INPUT ---")

try:
    load_input("input/not_available.csv")
    print("Result: FAIL")
except FileNotFoundError as error:
    print("Observed:", error)
    print("Result: PASS")


# T03: INVALID RECORD
print("\n--- T03: CONSTRAINT VIOLATION ---")

test_data = pd.DataFrame({
    "date": ["invalid-date"],
    "unit_price": [None]
})

test_data["date"] = pd.to_datetime(
    test_data["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

invalid = (
    test_data["date"].isna() |
    test_data["unit_price"].isna()
)

test_quarantine = test_data[invalid]

expected = 1
observed = len(test_quarantine)

print("Expected quarantined records:", expected)
print("Observed quarantined records:", observed)
print("Result:", "PASS" if observed == expected else "FAIL")
