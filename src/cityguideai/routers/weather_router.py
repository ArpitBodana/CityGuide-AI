from fastapi import APIRouter, HTTPException

from src.cityguideai.schemas.city_schema import CityRequest

from src.cityguideai.services.weather import get_weather


router = APIRouter(
    prefix="/api/weather",
    tags=["Weather"]
)


@router.post("/")
def weather(request: CityRequest):

    try:

        return get_weather(request.city)

    except Exception as e:

        raise HTTPException(
            status_code=502,
            detail=str(e)
        )