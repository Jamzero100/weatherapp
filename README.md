# Simple Weather Reporter

This project demonstrates fetching real-time weather from the OpenWeatherMap API and printing a formatted report.

Files:

- [weather_console.py](weather_console.py): Console script that prompts for a city and prints a report.
- [weather_streamlit.py](weather_streamlit.py): Streamlit GUI to enter a city and show a rich report.
- [requirements.txt](requirements.txt): Python dependencies.
- [.env.example](.env.example): Example environment variable file.

Setup

1. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

2. Set your OpenWeatherMap API key. You can either export the variable in your shell or create a `.env` file.

Shell (PowerShell) temporary:

```powershell
$env:OPENWEATHER_API_KEY="YOUR_KEY_HERE"   # session only
```

Or create a `.env` file in the project root (recommended). Copy from the example:

```powershell
copy .env.example .env
# then edit .env and set OPENWEATHER_API_KEY
```

The scripts load `.env` automatically using `python-dotenv`.

Run console script

```powershell
python weather_console.py
```

Run Streamlit app

```powershell
streamlit run weather_streamlit.py
```

Notes

- Sign up for a free API key at https://openweathermap.org/api.
- The console script will prompt for the API key if `OPENWEATHER_API_KEY` is not set.

Security

- **Do not commit secrets:** Keep your API keys out of version control. Add a `.env` file to the project root and do not commit it. A `.gitignore` file has been added to exclude `.env` and common Python artifacts.

