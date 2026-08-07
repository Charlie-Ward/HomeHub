from app.database.session import SessionLocal
from app.models.weather import Weather

db = SessionLocal()

weather = db.query(Weather).all()

for reading in weather:
    print(reading.temperature)
    print(reading.condition)

db.close()