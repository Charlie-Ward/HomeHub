from fastapi import APIRouter

from app.api.v1.routes.system import router as system_router
from app.api.v1.routes.weather import router as weather_router
from app.api.v1.routes.bins import router as bins_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(system_router)
api_router.include_router(weather_router)
api_router.include_router(bins_router)