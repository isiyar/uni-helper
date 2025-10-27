import asyncio

import httpx


async def get_coordinates(city: str, retries: int = 3):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "count": 1, "language": "ru"}
    for attempt in range(1, retries + 1):
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                resp = await client.get(url, params=params)
                resp.raise_for_status()
                data = resp.json()
            if not data.get("results"):
                return None
            res = data["results"][0]
            return {
                "lat": res["latitude"],
                "lon": res["longitude"],
                "name": res["name"],
                "country": res.get("country", ""),
            }
        except Exception:
            if attempt < retries:
                await asyncio.sleep(1)
                continue
            raise


async def get_weather(lat: float, lon: float, retries: int = 3):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weathercode",
        "timezone": "auto",
    }
    for attempt in range(1, retries + 1):
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                resp = await client.get(url, params=params)
                resp.raise_for_status()
                return resp.json().get("current", {})
        except Exception:
            if attempt < retries:
                await asyncio.sleep(1)
                continue
            raise
