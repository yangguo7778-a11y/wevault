from app.api.health import health_check
from app.main import app


def test_health_route_is_registered() -> None:
    registered_paths = {route.path for route in app.routes}

    assert "/health" in registered_paths


def test_health_handler_returns_ok_payload() -> None:
    assert health_check() == {"status": "ok"}
