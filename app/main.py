from fastapi import FastAPI
from app.api import forecast, stock, procurement, alerts
import app.api.po as po

app = FastAPI()

@app.get("/")
def health():
    return {"message": "Inventory Optimization API is running"}

app.include_router(forecast.router)
app.include_router(stock.router)
app.include_router(procurement.router)
app.include_router(alerts.router)
app.include_router(po.router)