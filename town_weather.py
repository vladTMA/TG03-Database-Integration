# town_weather.py
import aiohttp
import os

from dotenv import load_dotenv

load_dotenv()


# --- Получаем погоду в городе ---
async def get_weather(city):
    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric&lang=ru"
    )

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                return None
            return await resp.json()