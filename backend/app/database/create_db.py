from app.database.base import Base
from app.database.engine import engine

import app.models.weather

Base.metadata.create_all(bind=engine)