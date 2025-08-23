from fastapi import APIRouter

router = APIRouter()

@router.get("/alerts")
async def get_alerts():
    return {"message": "List of alerts"}

@router.get("/incidents")
async def get_incidents():
    return {"message": "List of incidents"}

@router.get("/metrics")
async def get_metrics():
    return {"message": "Simulation metrics"}