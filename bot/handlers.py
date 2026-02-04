from aiogram import Router, types, F
from aiogram.filters import Command

from .keyboards import main_keyboard
from .weather import get_weather
from .clothing import get_clothing_advice
from .ads import get_ad
from database import get_user, save_user, User

router = Router()


def format_response(weather_data: dict, gender: str = None, style: str = "practical") -> str:
    temp = weather_data["main"]["temp"]
    feels_like = weather_data["main"]["feels_like"]
    wind = weather_data["wind"]["speed"]
    weather_main = weather_data["weather"][0]["main"]
    description = weather_data["weather"][0]["description"]
    city = weather_data["name"]
    
    clothing = get_clothing_advice(temp, wind, weather_main, gender, style)
    ad = get_ad()
    
    return f"""
🌍 *{city}*

🌡 Температура: *{temp:.0f}°C* (ощущается как {feels_like:.0f}°C)
💨 Ветер: {wind} м/с
☁️ {description.capitalize()}

━━━━━━━━━━━━━━━━
*Что надеть сегодня:*

{clothing}

━━━━━━━━━━━━━━━━
{ad}
"""


@router.message(Command("start"))
async def cmd_start(message: types.Message):
    user = await get_user(message.from_user.id)
    if not user:
        user = User(user_id=message.from_user.id)
        await save_user(user)
    
    await message.answer(
        "👋 Привет! Я подскажу, что надеть по погоде.\n\n"
        "📍 Отправь геолокацию или настрой город в Настройках",
        reply_markup=main_keyboard()
    )


@router.message(F.text == "👔 Что надеть?")
async def quick_weather(message: types.Message):
    user = await get_user(message.from_user.id)
    
    if not user or not user.city:
        await message.answer("🏙 Сначала укажи город в Настройках!")
        return
    
    await message.answer("⏳ Смотрю погоду...")
    weather = await get_weather(city=user.city)
    
    if weather:
        await message.answer(
            format_response(weather, user.gender, user.style or "practical"),
            parse_mode="Markdown"
        )
    else:
        await message.answer("😕 Не удалось получить погоду.")


@router.message(F.location)
async def handle_location(message: types.Message):
    await message.answer("⏳ Смотрю погоду...")
    
    user = await get_user(message.from_user.id)
    
    weather = await get_weather(
        lat=message.location.latitude,
        lon=message.location.longitude
    )
    
    if weather:
        gender = user.gender if user else None
        style = user.style if user else "practical"
        await message.answer(format_response(weather, gender, style), parse_mode="Markdown")
    else:
        await message.answer("😕 Не удалось получить погоду.")


@router.message(F.text)
async def handle_city(message: types.Message):
    text = message.text.strip()
    
    # ОТЛАДКА — смотрим что приходит
    print(f">>> handle_city получил: '{text}'")
    print(f">>> Это настройки? {text == 'Настройки'}")
    
    # Игнорируем команды
    if text.startswith("/"):
        return
    
    # Игнорируем кнопки меню
    if "Настройки" in text or "Что надеть" in text or "геолокацию" in text:
        print(f">>> Игнорируем кнопку меню")
        return
    
    await message.answer("⏳ Смотрю погоду...")
    
    user = await get_user(message.from_user.id)
    weather = await get_weather(city=text)
    
    if weather:
        gender = user.gender if user else None
        style = user.style if user else "practical"
        await message.answer(format_response(weather, gender, style), parse_mode="Markdown")
    else:
        await message.answer("😕 Город не найден. Проверь название.")