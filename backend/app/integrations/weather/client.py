import requests
import logging

from app.core.settings import settings

logger = logging.getLogger(__name__)

class WeatherClient:


    BASE_URL = (
        "https://api.open-meteo.com/v1/forecast"
    )


    def get_weather(self):

        logger.info(
            "Fetching weather data"
        )

        params = {

            "latitude":
                settings.LATITUDE,

            "longitude":
                settings.LONGITUDE,

            "current":
                ",".join([
                    "temperature_2m",
                    "relative_humidity_2m",
                    "apparent_temperature",
                    "wind_speed_10m",
                    "weather_code",
                    "precipitation_probability",
                ])

        }

        response = requests.get(
            self.BASE_URL,
            params=params,
            timeout=10
        )


        response.raise_for_status()

        return response.json()
