import httpx
from cityguideai.core.config import settings

from cityguideai.services.location import get_coordinates




def get_weather(city: str):

    location = get_coordinates(city)

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_probability_max"
        ),
        "timezone": "auto",
        "forecast_days": 3
    }

    response = httpx.get(
        settings.WEATHER_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    return {
        "city": city,
        "current_weather": data.get("current", {}),
        "daily_forecast": data.get("daily", {}),
        "source": "Open-Meteo"
    }