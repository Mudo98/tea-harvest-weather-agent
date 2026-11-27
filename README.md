# Tea Harvest Weather Advisory Agent (Kericho, Kenya)

A Python AI agent built with Google Gemini (`google-genai`) and the OpenWeather API to assist tea estate field supervisors in Kericho, Kenya with daily harvesting decisions.

## Overview

The agent evaluates incoming questions from a field supervisor and conditionally invokes a live weather tool (`get_kericho_weather`) only when current weather or harvesting conditions are relevant. For general agronomy, plucking standards, or equipment inquiries, the agent answers directly without making unnecessary API calls.

## Key Features

- **Conditional Tool Calling:** Automatically determines whether a question requires live weather data or general agricultural knowledge.
- **Live 6-Hour Forecast Integration:** Queries the OpenWeather 5-day/3-hour forecast API for Kericho, Kenya (`Kericho,KE`) to retrieve current temperature, humidity, sky conditions, and precipitation forecasts for the next 6 hours.
- **Rule-Based Harvest Recommendations:**
  - **GOOD:** No rain expected in the next 6 hours, temperature between `15°C` and `25°C`, and low humidity (`< 70%`).
  - **BAD:** Active rain, rain expected within the next 6 hours, or temperatures above `28°C`.
  - **MODERATE / CAUTION:** High humidity without rain, or temperatures between `25°C` and `28°C`.

## Project Structure

```text
├── agent.py        # Main AI agent implementation and weather tool
├── .env            # Local environment variables (excluded from Git)
├── .gitignore      # Prevents sensitive files (.env) from being committed
└── README.md       # Project documentation
```

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone <YOUR_GITHUB_REPO_URL>
   cd <YOUR_REPO_FOLDER>
   ```

2. **Install required packages:**
   ```bash
   pip install google-genai requests python-dotenv
   ```

3. **Configure environment variables:**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   GEMINI_API_KEY=your_gemini_api_key
   OPENWEATHER_API_KEY=your_openweather_api_key
   ```

## Usage

Run the agent script to execute the built-in test scenarios:
```bash
python agent.py
```

### Example Test Scenarios
1. **Triggers Weather Tool:** *"Is today good for harvesting?"* — Fetches live Kericho weather and outputs a plain-language harvest recommendation.
2. **Direct Knowledge Response:** *"What is the standard plucking standard for high-quality black tea?"* — Explains the "two leaves and a bud" standard without calling the weather API.
3. **Direct Knowledge Response:** *"Remind me what gear the field workers need for manual plucking."* — Lists essential worker equipment without calling the weather API.
