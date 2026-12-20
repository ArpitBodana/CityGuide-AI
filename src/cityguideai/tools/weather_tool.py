from langchain_core.tools import tool
from cityguideai.services.weather import get_weather


@tool
def weather_tool(city: str) -> dict:
    """Get current weather and forecast for a city."""
    return get_weather(city)