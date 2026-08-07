from sqlalchemy.orm import Session

from app.integrations.weather.client import WeatherClient
from app.integrations.weather.mapper import map_weather_response

from app.repositories.weather_repository import WeatherRepository

import logging

logger = logging.getLogger(__name__)

class WeatherService:


    def __init__(self):

        self.client = WeatherClient()

        self.repository = WeatherRepository()



    def update(
        self,
        db: Session
    ):

        logger.info(
            "Updating weather data"
        )

        data = self.client.get_weather()


        weather_data = map_weather_response(
            data
        )


        return self.repository.create(
            db,
            weather_data
        )



    def latest(
        self,
        db: Session
    ):

        return self.repository.latest(db)