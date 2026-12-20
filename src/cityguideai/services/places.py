import httpx
from cityguideai.core.config import settings


HEADERS = {
    "User-Agent": "CityGuideAI/1.0 (contact: YOUR_EMAIL)",
    "Accept": "application/sparql-results+json"
}


def get_places(city: str):

    query = f"""
    SELECT DISTINCT
        ?place
        ?placeLabel
        ?coordinates
        ?description
    WHERE {{

        ?place wdt:P131* ?city ;
               wdt:P625 ?coordinates .

        ?city rdfs:label "{city}"@en .

        OPTIONAL {{
            ?place schema:description ?description .
            FILTER(LANG(?description) = "en")
        }}

        SERVICE wikibase:label {{
            bd:serviceParam wikibase:language "en".
        }}
    }}
    LIMIT 30
    """

    response = httpx.get(
        settings.WIKIDATA_URL,
        params={
            "query": query,
            "format": "json"
        },
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    results = response.json()["results"]["bindings"]

    places = []

    for item in results:

        places.append({
            "name": item["placeLabel"]["value"],
            "description": item.get(
                "description", {}
            ).get("value", ""),
            "coordinates": item["coordinates"]["value"]
        })

    return {
        "city": city,
        "total": len(places),
        "places": places
    }