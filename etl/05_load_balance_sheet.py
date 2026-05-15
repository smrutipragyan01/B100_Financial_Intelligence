import pandas as pd
from sqlalchemy import create_engine

# PostgreSQL connection
username = "postgres"
password = "09052005"
host = "localhost"
port = "5432"
database = "postgres"

engine = create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)

# Read clean file
df = pd.read_csv("data/clean/balancesheet_clean.csv")

# Clean columns
df.columns = df.columns.str.strip().str.lower()

# Load to PostgreSQL
df.to_sql(
    "fact_balance_sheet",
    engine,
    if_exists="replace",
    index=False
)

print("Balance sheet loaded successfully!")