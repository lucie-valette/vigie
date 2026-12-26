from datetime import timedelta
from vigie import is_online, check_accessibility
import requests

SITE = {"name": "Test", "url": "https://example.com"}


def test_is_online():
    assert is_online(200) == True
    assert is_online(404) == True
    assert is_online(500) == False
    assert is_online(503) == False

class FakeResponse:
    def __init__(self, status_code):
        self.status_code = status_code
        self.elapsed = timedelta(milliseconds=320)


def test_site_responds(monkeypatch):
    def fake_get(*args, **kwargs):
        return FakeResponse(200)

    monkeypatch.setattr("vigie.requests.get", fake_get)

    result = check_accessibility(SITE)

    assert result["online"] is True
    assert result["code"] == 200
    assert result["time_ms"] == 320

def test_server_error(monkeypatch):
    def fake_get(*args, **kwargs):
        return FakeResponse(500)

    monkeypatch.setattr("vigie.requests.get", fake_get)

    result = check_accessibility(SITE)

    assert result["online"] is False
    assert result["code"] == 500
    assert result["time_ms"] == 320

def test_site_does_not_respond(monkeypatch):
    def fake_get(*args, **kwargs):
        raise requests.exceptions.RequestException("Site not reachable")

    monkeypatch.setattr("vigie.requests.get", fake_get)

    result = check_accessibility(SITE)

    assert result["online"] is False
    assert result["code"] is None
    assert result["time_ms"] is None

def test_site_too_slow(monkeypatch):
    def fake_get(*args, **kwargs):
        raise requests.exceptions.Timeout("Site too slow")

    monkeypatch.setattr("vigie.requests.get", fake_get)

    result = check_accessibility(SITE)

    assert result["online"] is False
    assert result["code"] is None
    assert result["time_ms"] is None