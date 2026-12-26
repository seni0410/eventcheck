import httpx

URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT_SECONDS = 3.0

LABELS = [
    ({0}, "Ciel dégagé"),
    ({1, 2}, "Peu nuageux"),
    ({3}, "Couvert"),
    ({45, 48}, "Brouillard"),
    ({51, 53, 55, 56, 57}, "Bruine"),
    ({61, 63, 65, 66, 67}, "Pluie"),
    ({71, 73, 75, 77}, "Neige"),
    ({80, 81, 82}, "Averses"),
    ({85, 86}, "Averses de neige"),
    ({95, 96, 99}, "Orage"),
]


def describe(weather_code: int) -> str:
    for codes, label in LABELS:
        if weather_code in codes:
            return label
    return "Conditions inconnues"


def fetch_current_weather(
    latitude: float, longitude: float, client: httpx.Client | None = None
) -> dict | None:
    """Météo actuelle, ou None si l'API est lente, en panne ou illisible."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,weather_code",
    }
    try:
        if client is None:
            with httpx.Client(timeout=TIMEOUT_SECONDS) as own_client:
                response = own_client.get(URL, params=params)
        else:
            response = client.get(URL, params=params)
        response.raise_for_status()
        current = response.json()["current"]
        return {
            "temperature": float(current["temperature_2m"]),
            "weather_code": int(current["weather_code"]),
        }
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        return None
