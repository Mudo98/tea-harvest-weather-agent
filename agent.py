import json
import os
import requests
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load API keys from your .env file
load_dotenv()
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Initialize the official Gemini client (automatically reads GEMINI_API_KEY from .env)
client = genai.Client()

# 2. Define the Weather API Tool
def get_kericho_weather() -> str:
    """
    Get the current weather and 6-hour forecast for the tea estate in Kericho, Kenya.
    Call this whenever the user asks about weather conditions or whether it is good to harvest tea.
    """
    url = "https://" + "api." + "openweathermap.org/data/2.5/forecast"
    params = {
        "q": "Kericho,KE",
        "appid": OPENWEATHER_API_KEY,
        "units": "metric",
        "cnt": 3
    }
    
    response = requests.get(url, params=params, timeout=15)
    if response.status_code != 200:
        return json.dumps({"error": f"Failed to fetch weather: {response.text}"})
    
    data = response.json()
    intervals = data.get("list", [])
    if not intervals:
        return json.dumps({"error": "No forecast data available."})
    
    current = intervals[0]
    temp_c = current["main"]["temp"]
    humidity = current["main"]["humidity"]
    weather_desc = current["weather"][0]["description"]
    
    rain_expected = any(
        "rain" in item.get("weather", [{}])[0].get("main", "").lower() or item.get("rain")
        for item in intervals
    )
    
    result = {
        "location": "Kericho, Kenya",
        "current_temperature_c": temp_c,
        "humidity_percent": humidity,
        "current_condition": weather_desc,
        "rain_in_next_6_hours": rain_expected
    }
    print(f"[Tool Output: {result}]")
    return json.dumps(result)

# 3. System Instructions
SYSTEM_PROMPT = """
You are a helpful agricultural assistant for a field supervisor at a tea estate in Kericho, Kenya.
When the supervisor asks a question involving weather conditions or tea harvesting, call the `get_kericho_weather` tool first.

Use these exact rules to evaluate the weather data and give a practical recommendation in plain language:
- GOOD harvest conditions: No rain in the next 6 hours, temperature between 15°C and 25°C, and low humidity (generally under 70%).
- BAD harvest conditions: Active rain (or rain expected soon), or temperatures above 28°C.
- MODERATE/CAUTION conditions: Anything in between (e.g., high humidity without rain, or temperatures between 25°C and 28°C). Advise proceeding with caution.

If the user asks a general question unrelated to current weather or today's harvesting conditions, answer directly without calling the weather tool.
"""

# 4. Run the Agent
def run_agent(user_question: str):
    print(f"\nSupervisor: {user_question}")
    
    # Using chats.create handles automatic function calling cleanly without extra warnings
    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[get_kericho_weather],
            temperature=0.2
        )
    )
    response = chat.send_message(user_question)
    print(f"Assistant: {response.text}")


# 5. Test with 3 Questions
if __name__ == "__main__":
    test_questions = [
        "Is today good for harvesting?",
        "What is the standard plucking standard for high-quality black tea?",
        "Remind me what gear the field workers need for manual plucking."
    ]
    
    for q in test_questions:
        run_agent(q)
