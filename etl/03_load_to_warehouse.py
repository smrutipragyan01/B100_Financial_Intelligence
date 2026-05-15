from sqlalchemy import create_engine
import pandas as pd

engine = create_engine(
    "postgresql://postgres:09052005@localhost:5432/financial_warehouse"
)

df = pd.read_csv(
    "data/clean/profitandloss_clean.csv"
)

df.to_sql(
    "fact_profit_loss",
    engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully")