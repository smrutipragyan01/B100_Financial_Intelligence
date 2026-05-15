import pandas as pd
import numpy as np

# -----------------------------------
# READ DATA
# -----------------------------------

df = pd.read_csv("data/clean/profitandloss.csv")

# -----------------------------------
# CLEANING
# -----------------------------------

# Replace NULL values
df.replace(["NULL", "Null"], np.nan, inplace=True)

# Clean column names
df.columns = df.columns.str.strip()

# -----------------------------------
# SHOW COLUMN NAMES
# -----------------------------------

print("\nCOLUMNS:")
print(df.columns)

# -----------------------------------
# SHOW MISSING VALUES
# -----------------------------------

print("\nMISSING VALUES:")
print(df.isnull().sum())

# -----------------------------------
# SHOW FIRST ROWS
# -----------------------------------

print("\nFIRST 5 ROWS:")
print(df.head())

# -----------------------------------
# FIND YEAR COLUMN AUTOMATICALLY
# -----------------------------------

year_col = None

for col in df.columns:
    if "year" in col.lower():
        year_col = col
        break

print("\nDetected Year Column:", year_col)

# -----------------------------------
# CLEAN YEAR FORMAT
# -----------------------------------

if year_col:
    df[year_col] = df[year_col].astype(str)

    df[year_col] = df[year_col].str.replace("-", " ")

# -----------------------------------
# COMPUTED METRICS
# -----------------------------------

# Net Profit Margin
if "Net Profit" in df.columns and "Sales" in df.columns:

    df["net_profit_margin_pct"] = (
        df["Net Profit"] / df["Sales"]
    ) * 100

    print("\nNet Profit Margin Created")

else:
    print("\nNet Profit or Sales column not found")

# Debt to Equity
if (
    "Borrowings" in df.columns and
    "Equity Capital" in df.columns and
    "Reserves" in df.columns
):

    df["debt_to_equity"] = (
        df["Borrowings"] /
        (df["Equity Capital"] + df["Reserves"])
    )

    print("Debt to Equity Created")

else:
    print("Borrowings/Equity/Reserves columns not found")

# -----------------------------------
# SAVE CLEAN FILE
# -----------------------------------

df.to_csv(
    "data/clean/profitandloss_clean.csv",
    index=False
)

print("\nClean file saved successfully!")