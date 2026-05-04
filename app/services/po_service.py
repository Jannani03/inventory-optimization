from app.services.procurement_service import auto_procurement
from datetime import datetime
import random
from sqlalchemy import text
from app.core.database import engine

def generate_po_number():
    date = datetime.now().strftime("%Y%m%d")
    num = random.randint(100, 999)
    return f"PO{date}-{num}"

def get_vendor(material_id):
    vendor_map = {
        "MAT001": "Vendor_A",
        "MAT002": "Vendor_B",
        "MAT003": "Vendor_C"
    }
    return vendor_map.get(material_id, "Default_Vendor")

# ✅ CREATE + SAVE PO
def create_purchase_orders():
    recommendations = auto_procurement()
    pos = []

    with engine.connect() as conn:
        for item in recommendations:
            po = {
                "po_number": generate_po_number(),
                "material_id": item["material_id"],
                "plant": item["plant"],
                "vendor": get_vendor(item["material_id"]),
                "quantity": item["reorder_quantity"],
                "status": "CREATED"
            }

            # 🔥 Save into DB
            conn.execute(text("""
                INSERT INTO purchase_orders 
                (po_number, material_id, plant, vendor, quantity, status)
                VALUES (:po_number, :material_id, :plant, :vendor, :quantity, :status)
            """), po)

            pos.append(po)

        conn.commit()

    return pos


# ✅ GET ALL PO FROM DB
def get_all_purchase_orders():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM purchase_orders"))

        pos = []
        for row in result:
            pos.append({
                "po_number": row[0],
                "material_id": row[1],
                "plant": row[2],
                "vendor": row[3],
                "quantity": row[4],
                "status": row[5]
            })

    return pos