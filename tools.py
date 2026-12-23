from datetime import datetime

import requests

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text

    except requests.exceptions.RequestException as e:
        return f"Unable to fetch weather data: {e}"

def get_user_city():
    return "Banglore"

TOOLS = [
    {
        "type":"function",
        "function": {
            "name":"get_current_time",
            "description":"Get the current date and time",
            "parameters": {
                "type":"object",
                "properties": {}
            }
        }
    },
    {
        "type":"function",
        "function": {
            "name":"get_city_weather",
            "description":"Get the current weather of a city",
            "parameters": {
                "type":"object",
                "properties": {
                    "city": {
                        "type":"string",
                        "description":"The name of the city"
                    }
                },
                "required":["city"]
            }
        }
    },
    {
        "type":"function",
        "function": {
            "name":"get_user_city",
            "description":"Get the city of the user, if the input uses terms like 'my city', 'my location', 'where am I', etc.",
            "parameters": {
                "type":"object",
                "properties": {}
            }
        }
    }
]

FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "get_user_city": get_user_city
}