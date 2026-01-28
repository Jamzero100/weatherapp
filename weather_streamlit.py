import os
from dotenv import load_dotenv
import requests
from datetime import datetime
import streamlit as st

# Load environment variables from a .env file if present
load_dotenv()

API_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather(city: str, api_key: str):
    params = {"q": city, "appid": api_key, "units": "metric"}
    resp = requests.get(API_URL, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()


def format_report_md(data: dict) -> str:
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

    md = f"""
## Weather for {name}

- **Condition:** {desc}
- **Temperature:** {temp} °C (feels like {feels} °C)
- **Humidity:** {humidity}%
- **Pressure:** {pressure} hPa
- **Wind speed:** {wind_speed} m/s
- **Sunrise:** {sunrise_s}
- **Sunset:** {sunset_s}
"""
    return md


def main():
    st.title("Simple Weather Reporter")
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        st.warning("Set the OPENWEATHER_API_KEY environment variable for API access.")

    city = st.text_input("City (e.g. London,UK)")
    if st.button("Get Weather"):
        if not city:
            st.error("Please enter a city name.")
            return
        if not api_key:
            st.error("No API key available. Set OPENWEATHER_API_KEY.")
            return
        try:
            data = fetch_weather(city, api_key)
        except requests.HTTPError as e:
            if e.response is not None and e.response.status_code == 404:
                st.error("City not found. Check the name and try again.")
            else:
                st.error(f"HTTP error: {e}")
            return
        except requests.RequestException as e:
            st.error(f"Network error: {e}")
            return

        st.markdown(format_report_md(data))


if __name__ == "__main__":
    main()
