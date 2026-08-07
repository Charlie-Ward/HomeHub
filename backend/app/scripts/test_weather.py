from app.database.session import SessionLocal
from app.models.weather import Weather

db = SessionLocal()

weather = Weather(
    temperature=18.6,
    condition="Sunny",
    humidity=64,
    wind_speed=7.2
)

db.add(weather)

db.commit()

db.close()