import os
from dotenv import load_dotenv
import requests


#Read API key from .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_AI_KEY")

class WeatherError(Exception):
    pass

def get_data(url, params):
    if not API_KEY:
        raise WeatherError("API key is missing.")

    params["appid"] = API_KEY
    params["units"] = "metric"

    try:
        response = requests.get(url, params=params, timeout=10)
    except requests.exceptions.Timeout:   
        raise WeatherError("The request timed out. Please try again.")
    except requests.exceptions.ConnectionError:
        raise WeatherError("No internet connection. Please check your network.")
    except requests.exceptions.RequestException:
        raise WeatherError("Something went wrong when contacting weather service.")

    code = response.status_code
    if code == 401:
        raise WeatherError("Invalid API key.")
    elif code == 404:
        raise WeatherError("City not found.")
    elif code == 429:
        raise WeatherError("Rate limit reached. Please wait and try again.")
    elif code >= 500:
        raise WeatherError("Weather service is down. Please try again later.")
    elif code != 200:
        raise WeatherError("Unexpected error from the weather service.")

    try:
        data = response.json()
    except ValueError:
        raise WeatherError("The weather service sent an invalid response.")    



