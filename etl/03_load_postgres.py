from sqlalchemy import create_engine
import pandas as pd

# -----------------------------------
# DATABASE CONNECTION
# -----------------------------------

engine = create_engine(
    "postgresql://postgres:09052005@localhost:5432/financial_warehouse"
)

# -----------------------------------
# READ CLEAN FILE
# -----------------------------------

df = pd.read_csv(
    "data/clean/profitandloss_clean.csv"
)

# -----------------------------------
# LOAD TO POSTGRESQL
# -----------------------------------

df.to_sql(
    "fact_profit_loss",
    engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully into PostgreSQL!")