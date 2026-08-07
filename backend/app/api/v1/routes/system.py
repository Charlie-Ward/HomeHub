from datetime import datetime

from fastapi import APIRouter

from app.core.settings import settings

router = APIRouter(
    prefix="/system",
    tags=["System"]
)


@router.get("/health")
def health():

    return {
        "status": "healthy",
        "time": datetime.now()
    }


@router.get("/info")
def info():

    return {
        "name": settings.PROJECT_NAME,
        "version": settings.VERSION
    }