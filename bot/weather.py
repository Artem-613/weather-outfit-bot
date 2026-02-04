import aiohttp
from config import WEATHER_API_KEY


async def get_weather(lat: float = None, lon: float = None, city: str = None) -> dict:
    async with aiohttp.ClientSession() as session:
        if city:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=ru"
        else:
            url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric&lang=ru"
        
        async with session.get(url) as response:
            # Добавляем отладку
            print(f"URL: {url}")
            print(f"Status: {response.status}")
            
            data = await response.json()
            print(f"Response: {data}")
            
            if response.status == 200:
                return data
            return None