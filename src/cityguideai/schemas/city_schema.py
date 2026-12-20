from pydantic import BaseModel, Field


class CityRequest(BaseModel):

    city: str = Field(
        min_length=2,
        max_length=100
    )