from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


def main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="👔 Что надеть?")],
            [KeyboardButton(text="📍 Отправить геолокацию", request_location=True)],
            [KeyboardButton(text="🔧 Настройки")]
        ],
        resize_keyboard=True
    )


def settings_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🏙 Город", callback_data="set_city")],
        [InlineKeyboardButton(text="👤 Пол", callback_data="set_gender")],
        [InlineKeyboardButton(text="🎨 Стиль одежды", callback_data="set_style")],
        [InlineKeyboardButton(text="🔔 Утренняя рассылка", callback_data="set_notify")],
        [InlineKeyboardButton(text="❌ Закрыть", callback_data="close_settings")]
    ])


def gender_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👨 Мужской", callback_data="gender_male")],
        [InlineKeyboardButton(text="👩 Женский", callback_data="gender_female")],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="back_settings")]
    ])


def style_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👔 Строгий / Офис", callback_data="style_formal")],
        [InlineKeyboardButton(text="😎 Молодёжный / Casual", callback_data="style_casual")],
        [InlineKeyboardButton(text="🤪 Смешной / Креативный", callback_data="style_fun")],
        [InlineKeyboardButton(text="🎒 Практичный", callback_data="style_practical")],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="back_settings")]
    ])


def notify_keyboard(is_enabled: bool):
    status = "✅ Включена" if is_enabled else "❌ Выключена"
    toggle_text = "Выключить" if is_enabled else "Включить"
    
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"Рассылка: {status}", callback_data="ignore")],
        [InlineKeyboardButton(text=f"🔄 {toggle_text}", callback_data="toggle_notify")],
        [
            InlineKeyboardButton(text="06:00", callback_data="time_06:00"),
            InlineKeyboardButton(text="07:00", callback_data="time_07:00"),
            InlineKeyboardButton(text="08:00", callback_data="time_08:00"),
        ],
        [
            InlineKeyboardButton(text="09:00", callback_data="time_09:00"),
            InlineKeyboardButton(text="10:00", callback_data="time_10:00"),
        ],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="back_settings")]
    ])