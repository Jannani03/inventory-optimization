from app.sap.data_fetch import get_stock_data, get_demand_data
from app.services.stock_service import predict_stock


def auto_procurement():
    stock_df = get_stock_data()

    recommendations = []

    for _, row in stock_df.iterrows():
        material_id = row["material_id"]
        plant = row["plant"]

        result = predict_stock(material_id, plant)

        if "error" in result:
            continue

        current_stock = result["current_stock"]
        weekly_demand = result["predicted_weekly_demand"]
        days_left = result["days_left"]

        # 🚀 Core Logic (MRP style)
        if days_left < 5:
            reorder_qty = int((weekly_demand * 2) - current_stock)

            recommendations.append({
                "material_id": material_id,
                "plant": plant,
                "current_stock": current_stock,
                "weekly_demand": weekly_demand,
                "days_left": days_left,
                "reorder_quantity": max(reorder_qty, 0),
                "priority": "HIGH",
                "action": "Place order immediately"
            })

        elif days_left < 10:
            reorder_qty = int((weekly_demand * 1.5) - current_stock)

            recommendations.append({
                "material_id": material_id,
                "plant": plant,
                "current_stock": current_stock,
                "weekly_demand": weekly_demand,
                "days_left": days_left,
                "reorder_quantity": max(reorder_qty, 0),
                "priority": "MEDIUM",
                "action": "Plan procurement soon"
            })

    return recommendations