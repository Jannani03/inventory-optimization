import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///inventory.db")

# Load Excel
demand = pd.read_excel("inventory_dummy_data.xlsx", sheet_name="demand")
stock = pd.read_excel("inventory_dummy_data.xlsx", sheet_name="stock")

# Save to DB
demand.to_sql("demand", engine, if_exists="replace", index=False)
stock.to_sql("stock", engine, if_exists="replace", index=False)

print("Data loaded to DB")