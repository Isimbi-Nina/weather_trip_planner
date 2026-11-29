import os
from dotenv import load_dotenv
import requests
import time


#Read API key from .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

geo_url = "https://api.openweathermap.org/geo/1.0/direct"
current_weather_url = "https://api.openweathermap.org/data/2.5/weather"
forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

cache = {}
CACHE_SECONDS = 600



class WeatherError(Exception):
    pass


#Calling the API to return json
def get_data(url, params):
    if not API_KEY:
        raise WeatherError("API key is missing.")

    cache_key = url + str(sorted(params.items()))
    if cache_key in cache and time.time() - cache[cache_key][0] < CACHE_SECONDS:
        return cache[cache_key][1]
    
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
      
    cache[cache_key] = (time.time(), data)
    return data

#Use the geocoding endpoint to get the city's location in terms of longitude and latitude
def get_location(city):
    city = city.strip()
    if city == "":
        raise WeatherError("Please type a city name.")

    if len(city) > 50:
        raise WeatherError("The city name is too long. Max is 50 characters.")
    for letter in city:
        if not (letter.isalpha() or letter in " -.',"):
            raise WeatherError("City names can only contain letters,spaces and - . ' ,")

    data = get_data(geo_url, {"q": city.lower(), "limit": 1})
    if not isinstance(data, list) or len(data) ==0:
        raise WeatherError("City '" + city + "' not found. Please check your spelling.")

    try:
        name = data[0]["name"] + ", " + data[0]["country"]
        return name, data[0]["lat"], data[0]["lon"]
    except (KeyError, TypeError):
        raise WeatherError("The weather service sent an incomplete response.")

    
#Return city name with its current weather
def get_current_weather(city):
    name, lat, lon = get_location(city)
    data = get_data(current_weather_url, {"lat": lat, "lon": lon})

    try:
        weather = {
            "temp": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "wind": data["wind"]["speed"],
            "condition": data["weather"][0]["description"],
        }
    except (KeyError, IndexError, TypeError):
        raise WeatherError("The weather service sent an incomplete response.")
    return name, weather


#Return city name with list of days and their forecast
def get_forecast(city):
    name, lat, lon = get_location(city)
    data = get_data(forecast_url, {"lat": lat, "lon": lon})

    try:
        groups= {}
        for item in data["list"]:
            date =  item["dt_txt"][:10]
            if date not in groups:
                groups[date] = {"temps": [], "conditions": [], "rains": []}
            groups[date]["temps"].append(item["main"]["temp"])
            groups[date]["conditions"].append(item["weather"][0]["description"])
            groups[date]["rains"].append(item["pop"] * 100)

        days = []
        for date in groups:
            group = groups[date]
            days.append({
                "date": date,
                "temp_min": min(group["temps"]),
                "temp_max": max(group["temps"]),
                "condition": max(group["conditions"], key=group["conditions"].count),
                "rain_chance": round(max(group["rains"])),
            })
    except (KeyError, IndexError, TypeError):
        raise WeatherError("The weather service sent an inconplete response.")       

    if len(days) == 0:
        raise WeatherError("The weather service sent an empty forecast.")
    return name, days     







    



