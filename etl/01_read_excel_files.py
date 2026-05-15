import pandas as pd
from pathlib import Path

# Create output folder
Path("data/clean").mkdir(parents=True, exist_ok=True)

files = [
    "companies",
    "analysis",
    "balancesheet",
    "cashflow",
    "profitandloss",
    "documents"
]

for file in files:

    df = pd.read_excel(f"data/raw/{file}.xlsx")

    print(f"\n{file.upper()}")
    print(df.head())

    # Save CSV
    df.to_csv(f"data/clean/{file}.csv", index=False)

    print(f"{file}.csv saved successfully")