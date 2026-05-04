import pandas as pd
from app.core.database import engine

def get_demand_data():
    return pd.read_sql("SELECT * FROM demand", engine)

def get_stock_data():
    return pd.read_sql("SELECT * FROM stock", engine)