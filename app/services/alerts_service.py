from app.services.stock_service import predict_stock
from app.sap.data_fetch import get_stock_data


def get_alerts():
    stock_df = get_stock_data()

    alerts = []

    for _, row in stock_df.iterrows():
        material_id = row["material_id"]
        plant = row["plant"]

        result = predict_stock(material_id, plant)

        if "error" in result:
            continue

        days = result["days_left"]

        if days < 5:
            alerts.append({
                "material_id": material_id,
                "plant": plant,
                "risk": "HIGH",
                "action": "Immediate reorder required",
                "days_left": days
            })

        elif days < 10:
            alerts.append({
                "material_id": material_id,
                "plant": plant,
                "risk": "MEDIUM",
                "action": "Reorder soon",
                "days_left": days
            })

    return alerts