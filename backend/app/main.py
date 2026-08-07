from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.settings import settings

from app.scheduler.scheduler import scheduler
from app.scheduler.jobs import update_weather

from app.core.logging import setup_logging
import logging

setup_logging()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)


app.include_router(api_router)

logger = logging.getLogger(__name__)


@app.on_event("startup")
def startup():

    logger.info(
        "Starting up application"
    )

    scheduler.add_job(
        update_weather,
        "interval",
        minutes=settings.WEATHER_UPDATE_INTERVAL
    )


    scheduler.start()