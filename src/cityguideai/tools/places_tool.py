from langchain_core.tools import tool
from cityguideai.services.places import get_places


@tool
def places_tool(city: str) -> dict:
    """
    Find tourist attractions, museums,
    parks and historical places in a city.
    """
    return get_places(city)