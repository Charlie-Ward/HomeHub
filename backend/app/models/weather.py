from datetime import datetime

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.base import Base


class Weather(Base):

    __tablename__ = "weather"


    id: Mapped[int] = mapped_column(
        primary_key=True
    )


    temperature: Mapped[float]

    feels_like: Mapped[float]

    humidity: Mapped[int]

    wind_speed: Mapped[float]

    weather_code: Mapped[int]

    precipitation_probability: Mapped[float]

    recorded_at: Mapped[datetime] = mapped_column(
        default=datetime.utcnow
    )