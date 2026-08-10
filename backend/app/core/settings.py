from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str
    VERSION: str
    DEBUG: bool

    HOST: str
    PORT: int

    LOG_LEVEL: str

    TIMEZONE: str

    LATITUDE: float
    LONGITUDE: float
    WEATHER_UPDATE_INTERVAL: int

    CARDIFF_UPRN: str

    class Config:
        env_file = ".env"

settings = Settings()