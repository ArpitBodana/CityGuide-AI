from cityguideai.tools.location_tool import location_tool
from cityguideai.tools.places_tool import places_tool
from cityguideai.tools.weather_tool import weather_tool


def test_location():

    print("\nTesting Location Tool")

    result = location_tool.invoke({
        "city": "Indore, Madhya Pradesh, India"
    })

    print(result)


def test_places():

    print("\nTesting Places Tool")

    result = places_tool.invoke({
        "city": "Indore, Madhya Pradesh, India"
    })

    print(result)


def test_weather():

    print("\nTesting Weather Tool")

    result = weather_tool.invoke({
        "city": "Indore, Madhya Pradesh, India"
    })

    print(result)


if __name__ == "__main__":

    test_location()

    test_places()

    test_weather()