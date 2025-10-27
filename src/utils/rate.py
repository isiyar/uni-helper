import httpx

from src.settings import Settings


async def fetch_rates(source: str, currencies: list):
    settings = Settings()
    url = "https://api.exchangerate.host/live"
    params = {
        "source": source.upper(),
        "currencies": ",".join(currencies).upper(),
        "access_key": settings.bot.access_key,
    }
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if not data.get("success", True):
            return None
        return data.get("quotes", {})
