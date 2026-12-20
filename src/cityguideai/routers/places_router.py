from fastapi import APIRouter, HTTPException

from cityguideai.schemas.city_schema import CityRequest

from cityguideai.services.places import get_places


router = APIRouter(
    prefix="/api/places",
    tags=["Places"]
)


@router.post("/")
def places(request: CityRequest):

    try:

        return get_places(request.city)

    except Exception as e:

        raise HTTPException(
            status_code=502,
            detail=str(e)
        )