from datetime import datetime

from pydantic import BaseModel



class WeatherResponse(BaseModel):

    temperature: float

    feels_like: float

    humidity: int

    wind_speed: float

    weather_code: int

    recorded_at: datetime



    model_config = {
        "from_attributes": True
    }