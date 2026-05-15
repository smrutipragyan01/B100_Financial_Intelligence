import pandas as pd
import numpy as np

# Read Excel file
df = pd.read_excel("data/raw/balancesheet.xlsx")

# Use first row as header
df.columns = df.iloc[0]

# Remove first row
df = df[1:]

# Clean column names
df.columns = (
    df.columns
    .astype(str)
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Replace NULL values
df.replace(["NULL", "Null"], np.nan, inplace=True)

# Save cleaned file
df.to_csv(
    "data/clean/balancesheet_clean.csv",
    index=False
)

print("Balance sheet cleaned successfully!")
print(df.head())