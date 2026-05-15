import pandas as pd
from sqlalchemy import create_engine

# PostgreSQL credentials
username = "postgres"
password = "09052005"
host = "localhost"
port = "5432"
database = "postgres"

# Create database connection
engine = create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)

# Read Excel file
df = pd.read_excel("data/raw/companies.xlsx")

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Load into PostgreSQL
df.to_sql(
    "dim_company",
    engine,
    if_exists="replace",
    index=False
)

print("Company dimension loaded successfully!")
print(df.head())