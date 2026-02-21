import requests
import os

def fetch_weather(location: str) -> dict:
    """
    Fetch weather data from OpenWeatherMap API
    
    Args:
        location: City name (e.g., "San Francisco")
    
    Returns:
        Dictionary with weather information
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        raise ValueError("OPENWEATHER_API_KEY not set in environment")
    
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": location,
        "appid": api_key,
        "units": "metric"
    }
    
    response = requests.get(url, params=params)
    response.raise_for_status()
    
    data = response.json()
    
    return {
        "location": data["name"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
        "pressure": data["main"]["pressure"]
    }


def format_weather_data(weather: dict) -> str:
    """Format weather data for AI processing"""
    return f"""
Current weather in {weather['location']}:
- Temperature: {weather['temperature']}°C (feels like {weather['feels_like']}°C)
- Conditions: {weather['description']}
- Humidity: {weather['humidity']}%
- Wind Speed: {weather['wind_speed']} m/s
- Pressure: {weather['pressure']} hPa
"""
