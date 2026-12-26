import httpx

from app.services.open_meteo import describe, fetch_current_weather


def make_client(handler) -> httpx.Client:
    return httpx.Client(transport=httpx.MockTransport(handler))


def test_parses_open_meteo_response():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["params"] = dict(request.url.params)
        return httpx.Response(
            200, json={"current": {"temperature_2m": 14.5, "weather_code": 3}}
        )

    result = fetch_current_weather(36.64, 4.9, client=make_client(handler))
    assert result == {"temperature": 14.5, "weather_code": 3}
    assert seen["params"]["latitude"] == "36.64"
    assert seen["params"]["current"] == "temperature_2m,weather_code"


def test_http_error_returns_none():
    client = make_client(lambda request: httpx.Response(500))
    assert fetch_current_weather(36.64, 4.9, client=client) is None


def test_timeout_returns_none():
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectTimeout("trop lent", request=request)

    assert fetch_current_weather(36.64, 4.9, client=make_client(handler)) is None


def test_malformed_response_returns_none():
    client = make_client(lambda request: httpx.Response(200, json={"foo": 1}))
    assert fetch_current_weather(36.64, 4.9, client=client) is None


def test_describe_weather_codes():
    assert describe(0) == "Ciel dégagé"
    assert describe(3) == "Couvert"
    assert describe(95) == "Orage"
    assert describe(999) == "Conditions inconnues"
