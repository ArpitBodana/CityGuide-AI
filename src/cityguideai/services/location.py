import httpx
from cityguideai.core.config import settings


def get_coordinates(city: str):

    params = {
        "q": city,
        "format": "jsonv2",
        "limit": 1
    }

    headers = {
        "User-Agent": "CityGuideAI/1.0"
    }

    response = httpx.get(
        settings.NOMINATIM_URL,
        params=params,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    if not data:
        raise ValueError("City not found")

    return {
        "city": data[0]["display_name"],
        "latitude": float(data[0]["lat"]),
        "longitude": float(data[0]["lon"])
    }