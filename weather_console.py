import os
from dotenv import load_dotenv
import requests
from datetime import datetime

# Load environment variables from a .env file if present
load_dotenv()

API_URL = "https://api.openweathermap.org/data/2.5/forecast"


def get_api_key():
    key = os.environ.get("OPENWEATHER_API_KEY")
    if not key:
        key = input("Enter your OpenWeatherMap API key: ").strip()
    return key


def fetch_weather(city: str, api_key: str):
    params = {"q": city, "appid": api_key, "units": "metric"}
    resp = requests.get(API_URL, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()


def format_report(data: dict) -> str:
    name = data.get("name")
    sys = data.get("sys", {})
    weather = data.get("weather", [{}])[0]
    main = data.get("main", {})
    wind = data.get("wind", {})

    desc = weather.get("description", "N/A").capitalize()
    temp = main.get("temp")
    feels = main.get("feels_like")
    humidity = main.get("humidity")
    pressure = main.get("pressure")
    wind_speed = wind.get("speed")

    sunrise = sys.get("sunrise")
    sunset = sys.get("sunset")
    sunrise_s = datetime.fromtimestamp(sunrise).strftime("%H:%M:%S") if sunrise else "N/A"
    sunset_s = datetime.fromtimestamp(sunset).strftime("%H:%M:%S") if sunset else "N/A"

    lines = [
        f"Weather for {name}",
        f"Condition : {desc}",
        f"Temperature : {temp} °C (feels like {feels} °C)",
        f"Humidity : {humidity}%",
        f"Pressure : {pressure} hPa",
        f"Wind speed : {wind_speed} m/s",
        f"Sunrise : {sunrise_s}",
        f"Sunset : {sunset_s}",
    ]
    return "\n".join(lines)


def main():
    api_key = get_api_key()
    if not api_key:
        print("No API key provided. Set OPENWEATHER_API_KEY or enter one when prompted.")
        return

    city = input("Enter city name (e.g. London,UK or Tokyo): ").strip()
    if not city:
        print("No city entered. Exiting.")
        return

    try:
        data = fetch_weather(city, api_key)
    except requests.HTTPError as e:
        if e.response is not None and e.response.status_code == 404:
            print("City not found. Please check the name and try again.")
        else:
            print(f"HTTP error: {e}")
        return
    except requests.RequestException as e:
        print(f"Network error: {e}")
        return

    report = format_report(data)
    print("\n" + report)


if __name__ == "__main__":
    main()
