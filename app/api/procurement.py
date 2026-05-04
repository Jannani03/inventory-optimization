from fastapi import APIRouter
from app.services.procurement_service import auto_procurement

router = APIRouter()

@router.get("/auto-procurement")
def procurement():
    return auto_procurement()