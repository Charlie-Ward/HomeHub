from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.weather import WeatherResponse

from app.services.weather_service import WeatherService


router = APIRouter(
    prefix="/weather",
    tags=["Weather"]
)


service = WeatherService()



@router.get(
    "/current",
    response_model=WeatherResponse
)
def current_weather(
    db: Session = Depends(get_db)
):

    return service.latest(db)