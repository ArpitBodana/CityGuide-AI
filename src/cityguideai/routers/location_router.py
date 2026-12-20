from fastapi import APIRouter, HTTPException

from cityguideai.schemas.city_schema import CityRequest

from cityguideai.services.location import get_coordinates


router = APIRouter(
    prefix="/api/location",
    tags=["Location"]
)


@router.post("/")
def location(request: CityRequest):

    try:

        return get_coordinates(request.city)

    except Exception as e:

        raise HTTPException(
            status_code=502,
            detail=str(e)
        )