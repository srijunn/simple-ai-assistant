import os
import json
import requests

from Utilities.utilities import log
from datetime import datetime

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
    return os.getenv("USER_CITY")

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
            "description":"Use this function whenever the user asks about current weather, temperature, or weather conditions in a specific city.",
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

def run_tool(tool_call):
    func_name = tool_call.function.name
    func_args = {}

    try:
        func_args = json.loads(tool_call.function.arguments or "{}")
        log(f"{func_name}({func_args})")
        fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
        result = fn(**func_args)

    except Exception as e:
        result = f"Error while executing '{func_name}': {e}"

    log(f"   -> {result}")
    return result