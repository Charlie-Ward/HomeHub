from sqlalchemy.orm import Session

from app.models.weather import Weather


class WeatherRepository:


    def create(
        self,
        db: Session,
        weather_data: dict
    ):

        weather = Weather(
            **weather_data
        )


        db.add(weather)

        db.commit()

        db.refresh(weather)


        return weather



    def latest(
        self,
        db: Session
    ):

        return (
            db.query(Weather)
            .order_by(
                Weather.recorded_at.desc()
            )
            .first()
        )