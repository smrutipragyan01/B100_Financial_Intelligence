import pandas as pd
from sqlalchemy import create_engine

username = "postgres"
password = "09052005"
host = "localhost"
port = "5432"
database = "postgres"

engine = create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)

df = pd.read_csv("data/clean/cashflow_clean.csv")

df.columns = df.columns.str.strip().str.lower()

df.to_sql(
    "fact_cash_flow",
    engine,
    if_exists="replace",
    index=False
)

print("Cashflow loaded successfully!")