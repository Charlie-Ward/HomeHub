from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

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

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://192.168.86.234:5173",
        "http://192.168.86.234:4173",
        "http://192.168.86.234",
        "http://localhost",
        "http://127.0.0.1",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)

logger = logging.getLogger(__name__)


@app.on_event("startup")
def startup():

    logger.info(
        "Starting up application"
    )

    update_weather()

    scheduler.add_job(
        update_weather,
        "interval",
        minutes=settings.WEATHER_UPDATE_INTERVAL
    )


    scheduler.start()