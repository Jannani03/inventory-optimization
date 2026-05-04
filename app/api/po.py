from fastapi import APIRouter
from app.services.po_service import create_purchase_orders, get_all_purchase_orders

router = APIRouter()

@router.get("/create-po")
def create_po():
    return create_purchase_orders()

@router.get("/get-po")
def get_po():
    return get_all_purchase_orders()