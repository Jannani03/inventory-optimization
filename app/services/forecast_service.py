from app.sap.data_fetch import get_demand_data
from app.ai.forecasting import simple_forecast

def get_forecast(material_id: str):
    df = get_demand_data()
    forecast = simple_forecast(df, material_id)

    return {
        "material_id": material_id,
        "predicted_demand": float(forecast)
    }