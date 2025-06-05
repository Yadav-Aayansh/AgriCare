# AgriCare/server/utils/location.py

from server.config import Config
from server.utils.httpx import get_http_client

GOOGLE_MAPS_API_KEY = Config.GOOGLE_MAPS_API_KEY

async def reverse_geocode(latitude: float, longitude: float) -> str:
    url = "https://maps.googleapis.com/maps/api/geocode/json"
    params = {
        "latlng": f"{latitude},{longitude}",
        "key": GOOGLE_MAPS_API_KEY
    }

    client = get_http_client()
    response = await client.get(url=url, params=params)
    data = response.json()

    if data.get("status") == "OK":
        return data['results'][0]['formatted_address']
    else:
        raise Exception(f"Error: {data['status']}")



