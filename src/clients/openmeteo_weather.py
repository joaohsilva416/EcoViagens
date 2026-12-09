import requests
import logging

def openmeteo_weather(params: dict, url: str = "https://archive-api.open-meteo.com/v1/archive"):
    """
    Function to request the weather for the Open-Meteo API
    Params must give as a dict like:
    params = {
        "latitude": 52.52,
        "longitude": 13.41,
        "start_date": "2026-11-23",
        "end_date": "2026-12-07",
        "daily": "weather_code",
        "timezone": "auto" or your current timezone like "America/Sao_Paulo"
    }
    """

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.RequestException as e:
        logging.error(f"Error: {e}")
        return None
