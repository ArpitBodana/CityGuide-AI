from fastapi import FastAPI

from cityguideai.core.config import settings

from cityguideai.routers import (
    chat_router,
    places_router,
    weather_router,
    location_router
)
from cityguideai.core.logging_config import setup_logging

setup_logging()

app = FastAPI(

    title=settings.APP_NAME,

    description="AI Powered City Guide",

    version="1.0.0"

)


# Register routers

app.include_router(chat_router.router)

app.include_router(places_router.router)

app.include_router(weather_router.router)

app.include_router(location_router.router)


@app.get("/")
def home():

    return {

        "message": "Welcome to CityGuide AI",

        "status": "running"

    }