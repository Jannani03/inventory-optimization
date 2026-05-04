from fastapi import APIRouter
from app.services.stock_service import predict_stock

router = APIRouter(prefix="/api/v1")

@router.get("/stock-prediction")
def stock_prediction(material_id: str, plant: str):
    return predict_stock(material_id, plant)