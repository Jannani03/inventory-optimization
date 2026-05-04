from app.core.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS purchase_orders (
        po_number TEXT,
        material_id TEXT,
        plant TEXT,
        vendor TEXT,
        quantity INTEGER,
        status TEXT
    )
    """))
    conn.commit()

print("Table created successfully")