from langchain_core.tools import tool
from cityguideai.services.location import get_coordinates


@tool
def location_tool(city: str) -> dict:
    """Get latitude and longitude of a city."""
    return get_coordinates(city)