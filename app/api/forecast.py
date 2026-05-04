from fastapi import APIRouter
from app.services.forecast_service import get_forecast

router = APIRouter()

@router.get("/forecast-demand")
def forecast(material_id: str):
    return get_forecast(material_id)