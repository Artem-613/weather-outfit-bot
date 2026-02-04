from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from .keyboards import settings_keyboard, gender_keyboard, style_keyboard, notify_keyboard
from database import get_user, save_user, update_user_field, User

router = Router()


class SettingsStates(StatesGroup):
    waiting_city = State()


# ИСПРАВЛЕНО: ловим по содержимому слова "Настройки"
@router.message(F.text.contains("🔧 Настройки"))
async def show_settings(message: types.Message):
    print(">>> Настройки СРАБОТАЛИ!")
    
    user = await get_user(message.from_user.id)
    
    if not user:
        user = User(user_id=message.from_user.id)
        await save_user(user)
    
    city = user.city or "не указан"
    gender = {"male": "👨 Мужской", "female": "👩 Женский"}.get(user.gender, "не указан")
    style = {
        "formal": "👔 Строгий",
        "casual": "😎 Молодёжный", 
        "fun": "🤪 Смешной",
        "practical": "🎒 Практичный"
    }.get(user.style, "🎒 Практичный")
    notify = "✅ Вкл" if user.morning_notify else "❌ Выкл"
    
    await message.answer(
        f"⚙️ *Твои настройки:*\n\n"
        f"🏙 Город: {city}\n"
        f"👤 Пол: {gender}\n"
        f"🎨 Стиль: {style}\n"
        f"🔔 Рассылка: {notify} ({user.notify_time})\n\n"
        f"Что изменить?",
        reply_markup=settings_keyboard(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "set_city")
async def ask_city(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text("🏙 Напиши название города:")
    await state.set_state(SettingsStates.waiting_city)
    await callback.answer()


@router.message(SettingsStates.waiting_city)
async def save_city(message: types.Message, state: FSMContext):
    city = message.text.strip()
    await update_user_field(message.from_user.id, "city", city)
    await state.clear()
    await message.answer(f"✅ Город сохранён: {city}", reply_markup=settings_keyboard())


@router.callback_query(F.data == "set_gender")
async def ask_gender(callback: types.CallbackQuery):
    await callback.message.edit_text("👤 Выбери пол:", reply_markup=gender_keyboard())
    await callback.answer()


@router.callback_query(F.data.startswith("gender_"))
async def save_gender(callback: types.CallbackQuery):
    gender = callback.data.replace("gender_", "")
    await update_user_field(callback.from_user.id, "gender", gender)
    gender_text = "👨 Мужской" if gender == "male" else "👩 Женский"
    await callback.message.edit_text(f"✅ Пол сохранён: {gender_text}", reply_markup=settings_keyboard())
    await callback.answer()


@router.callback_query(F.data == "set_style")
async def ask_style(callback: types.CallbackQuery):
    await callback.message.edit_text("🎨 Выбери стиль одежды:", reply_markup=style_keyboard())
    await callback.answer()


@router.callback_query(F.data.startswith("style_"))
async def save_style(callback: types.CallbackQuery):
    style = callback.data.replace("style_", "")
    await update_user_field(callback.from_user.id, "style", style)
    
    styles = {
        "formal": "👔 Строгий",
        "casual": "😎 Молодёжный",
        "fun": "🤪 Смешной",
        "practical": "🎒 Практичный"
    }
    await callback.message.edit_text(f"✅ Стиль сохранён: {styles[style]}", reply_markup=settings_keyboard())
    await callback.answer()


@router.callback_query(F.data == "set_notify")
async def show_notify_settings(callback: types.CallbackQuery):
    user = await get_user(callback.from_user.id)
    await callback.message.edit_text(
        f"🔔 Утренняя рассылка\n\nВремя: {user.notify_time}",
        reply_markup=notify_keyboard(user.morning_notify)
    )
    await callback.answer()


@router.callback_query(F.data == "toggle_notify")
async def toggle_notify(callback: types.CallbackQuery):
    user = await get_user(callback.from_user.id)
    new_value = not user.morning_notify
    await update_user_field(callback.from_user.id, "morning_notify", int(new_value))
    
    await callback.message.edit_reply_markup(reply_markup=notify_keyboard(new_value))
    await callback.answer("✅ Рассылка включена" if new_value else "❌ Рассылка выключена")


@router.callback_query(F.data.startswith("time_"))
async def set_time(callback: types.CallbackQuery):
    time = callback.data.replace("time_", "")
    await update_user_field(callback.from_user.id, "notify_time", time)
    
    user = await get_user(callback.from_user.id)
    await callback.message.edit_text(
        f"🔔 Утренняя рассылка\n\nВремя: {time}",
        reply_markup=notify_keyboard(user.morning_notify)
    )
    await callback.answer(f"⏰ Время установлено: {time}")


@router.callback_query(F.data == "back_settings")
async def back_to_settings(callback: types.CallbackQuery):
    user = await get_user(callback.from_user.id)
    city = user.city or "не указан"
    gender = {"male": "👨 Мужской", "female": "👩 Женский"}.get(user.gender, "не указан")
    style = {
        "formal": "👔 Строгий",
        "casual": "😎 Молодёжный",
        "fun": "🤪 Смешной", 
        "practical": "🎒 Практичный"
    }.get(user.style, "🎒 Практичный")
    notify = "✅ Вкл" if user.morning_notify else "❌ Выкл"
    
    await callback.message.edit_text(
        f"⚙️ *Твои настройки:*\n\n"
        f"🏙 Город: {city}\n"
        f"👤 Пол: {gender}\n"
        f"🎨 Стиль: {style}\n"
        f"🔔 Рассылка: {notify} ({user.notify_time})\n\n"
        f"Что изменить?",
        reply_markup=settings_keyboard(),
        parse_mode="Markdown"
    )
    await callback.answer()


@router.callback_query(F.data == "close_settings")
async def close_settings(callback: types.CallbackQuery):
    await callback.message.delete()
    await callback.answer()


@router.callback_query(F.data == "ignore")
async def ignore_callback(callback: types.CallbackQuery):
    await callback.answer()