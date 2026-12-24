from fastapi import APIRouter
from app.api.v1 import endpoints_history, endpoints_predict, endpoints_system

api_router = APIRouter()
api_router.include_router(endpoints_system.router, tags=["System"])
api_router.include_router(endpoints_predict.router, tags=["Prediction"])
api_router.include_router(endpoints_history.router, tags=["History"])
