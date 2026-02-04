from datetime import datetime
from aiogram import Bot

from database import get_users_for_notification
from bot.weather import get_weather
from bot.clothing import get_clothing_advice
from bot.ads import get_ad


async def send_morning_notifications(bot: Bot):
    current_time = datetime.now().strftime("%H:00")
    users = await get_users_for_notification(current_time)
    
    for user in users:
        try:
            weather = await get_weather(city=user.city)
            if weather:
                temp = weather["main"]["temp"]
                feels_like = weather["main"]["feels_like"]
                wind = weather["wind"]["speed"]
                weather_main = weather["weather"][0]["main"]
                description = weather["weather"][0]["description"]
                
                clothing = get_clothing_advice(temp, wind, weather_main, user.gender, user.style)
                ad = get_ad()
                
                text = f"""
☀️ *Доброе утро!*

🌍 *{user.city}*
🌡 Температура: *{temp:.0f}°C* (ощущается как {feels_like:.0f}°C)
💨 Ветер: {wind} м/с
☁️ {description.capitalize()}

━━━━━━━━━━━━━━━━
*Что надеть сегодня:*

{clothing}

━━━━━━━━━━━━━━━━
{ad}
"""
                await bot.send_message(user.user_id, text, parse_mode="Markdown")
        except Exception as e:
            print(f"Ошибка отправки для {user.user_id}: {e}")