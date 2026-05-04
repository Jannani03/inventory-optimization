from app.sap.data_fetch import get_stock_data, get_demand_data
from app.ai.forecasting import simple_forecast
from app.ai.optimization import stock_prediction

def predict_stock(material_id: str, plant: str):
    stock_df = get_stock_data()
    demand_df = get_demand_data()

    stock_row = stock_df[
        (stock_df["material_id"] == material_id) &
        (stock_df["plant"] == plant)
    ]

    if stock_row.empty:
        return {"error": "Material not found"}

    current_stock = int(stock_row.iloc[0]["current_stock"])
    weekly_demand = float(simple_forecast(demand_df, material_id))

    days_left, status = stock_prediction(current_stock, weekly_demand)

    return {
        "material_id": material_id,
        "plant": plant,
        "current_stock": current_stock,
        "predicted_weekly_demand": weekly_demand,
        "days_left": float(days_left),
        "status": status
    }