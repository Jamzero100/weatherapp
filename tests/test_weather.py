import requests
import pytest

from weather_console import format_report, fetch_weather
from weather_streamlit import format_report_md


sample_api_response = {
    "name": "TestCity",
    "sys": {"sunrise": 1600000000, "sunset": 1600040000},
    "weather": [{"description": "clear sky"}],
    "main": {"temp": 20.5, "feels_like": 19.0, "humidity": 40, "pressure": 1012},
    "wind": {"speed": 3.4},
}


def mock_get_success(url, params=None, timeout=None):
    class MockResp:
        status_code = 200

        def raise_for_status(self):
            return None

        def json(self):
            return sample_api_response

    return MockResp()


def mock_get_404(url, params=None, timeout=None):
    class MockResp:
        status_code = 404

        def raise_for_status(self):
            resp = requests.Response()
            resp.status_code = 404
            raise requests.HTTPError(response=resp)

    return MockResp()


def test_format_report_contains_expected_fields():
    out = format_report(sample_api_response)
    assert "Weather for TestCity" in out
    assert "Condition" in out
    assert "Temperature" in out
    assert "Humidity" in out


def test_format_report_md_contains_expected_fields():
    md = format_report_md(sample_api_response)
    assert "## Weather for TestCity" in md
    assert "**Condition:**" in md
    assert "**Temperature:**" in md


def test_fetch_weather_success(monkeypatch):
    monkeypatch.setattr("requests.get", mock_get_success)
    data = fetch_weather("TestCity", "fake_key")
    assert data == sample_api_response


def test_fetch_weather_raises_on_http_error(monkeypatch):
    monkeypatch.setattr("requests.get", mock_get_404)
    with pytest.raises(requests.HTTPError):
        fetch_weather("NoSuchCity", "fake_key")
