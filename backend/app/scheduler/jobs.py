from app.database.session import SessionLocal

from app.services.weather_service import WeatherService


weather_service = WeatherService()



def update_weather():

    db = SessionLocal()


    try:

        weather_service.update(db)


    finally:

        db.close()