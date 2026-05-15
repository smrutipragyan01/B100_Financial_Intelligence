import pandas as pd
import numpy as np

# Read Excel file
df = pd.read_excel("data/raw/cashflow.xlsx")

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Replace NULL values
df.replace(["NULL", "Null"], np.nan, inplace=True)

# Standardize year column
if "year" in df.columns:
    df["year"] = df["year"].astype(str)
    df["year"] = df["year"].str.replace("-", " ")

# Save cleaned file
df.to_csv(
    "data/clean/cashflow_clean.csv",
    index=False
)

print("Cashflow cleaned successfully!")
print(df.head())