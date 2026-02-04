def get_clothing_advice(temp: float, wind: float, weather_main: str, 
                        gender: str = None, style: str = "practical") -> str:
    advice = []
    
    # Базовый слой по температуре
    if temp <= -10:
        advice.extend(get_cold_outfit(gender, style))
    elif temp <= 0:
        advice.extend(get_winter_outfit(gender, style))
    elif temp <= 10:
        advice.extend(get_autumn_outfit(gender, style))
    elif temp <= 18:
        advice.extend(get_light_outfit(gender, style))
    elif temp <= 25:
        advice.extend(get_warm_outfit(gender, style))
    else:
        advice.extend(get_hot_outfit(gender, style))
    
    # Ветер
    if wind > 10:
        advice.append("💨 Ветрено! Возьми ветровку")
    
    # Осадки
    if weather_main in ["Rain", "Drizzle", "Thunderstorm"]:
        advice.append("☔ Дождь — захвати зонт!")
    elif weather_main == "Snow":
        advice.append("❄️ Снег — одевайся теплее!")
    
    return "\n".join(advice)


# === Холодная погода (ниже -10) ===
def get_cold_outfit(gender: str, style: str) -> list:
    base = ["🧥 Тёплый пуховик", "🧣 Шарф, шапка, перчатки", "👢 Зимние ботинки"]
    
    if style == "formal":
        if gender == "female":
            return ["🧥 Шерстяное пальто с утеплителем", "👗 Тёплое платье + плотные колготки", "👢 Сапоги на устойчивом каблуке"]
        return ["🧥 Классическое пальто", "🧣 Кашемировый шарф", "👞 Утеплённые ботинки"]
    
    elif style == "casual":
        if gender == "female":
            return ["🧥 Пуховик оверсайз", "👖 Тёплые джоггеры", "👟 Угги или дутики"]
        return ["🧥 Пуховик", "👖 Тёплые карго", "👟 Высокие кроссовки с мехом"]
    
    elif style == "fun":
        return ["🧥 Яркий пуховик", "🧣 Цветной шарф и смешная шапка", "👢 Дутики с принтом"]
    
    return base  # practical


# === Зима (0 до -10) ===
def get_winter_outfit(gender: str, style: str) -> list:
    if style == "formal":
        if gender == "female":
            return ["🧥 Пальто", "👗 Юбка + тёплые колготки или брюки", "👢 Сапоги"]
        return ["🧥 Пальто или дублёнка", "👔 Рубашка + свитер", "👞 Зимние туфли"]
    
    elif style == "casual":
        if gender == "female":
            return ["🧥 Куртка-парка", "👖 Джинсы + свитер", "👟 Кроссовки на меху"]
        return ["🧥 Куртка", "👖 Джинсы + худи", "👟 Зимние кроссовки"]
    
    elif style == "fun":
        return ["🧥 Куртка с ушками на капюшоне", "🧣 Весёлый шарф", "👢 Яркие ботинки"]
    
    return ["🧥 Зимняя куртка", "🧣 Шапка и шарф", "👢 Тёплая обувь"]


# === Осень/Весна (0-10) ===
def get_autumn_outfit(gender: str, style: str) -> list:
    if style == "formal":
        if gender == "female":
            return ["🧥 Тренч или пальто", "👗 Платье или костюм", "👠 Ботильоны"]
        return ["🧥 Тренч", "👔 Костюм", "👞 Оксфорды"]
    
    elif style == "casual":
        if gender == "female":
            return ["🧥 Джинсовка + худи", "👖 Джинсы", "👟 Кеды или ботинки"]
        return ["🧥 Бомбер или косуха", "👖 Чиносы", "👟 Кроссовки"]
    
    elif style == "fun":
        return ["🧥 Яркая куртка", "👕 Футболка с принтом", "👟 Цветные кеды"]
    
    return ["🧥 Демисезонная куртка", "👖 Плотные брюки", "👟 Закрытая обувь"]


# === Прохладно (10-18) ===
def get_light_outfit(gender: str, style: str) -> list:
    if style == "formal":
        if gender == "female":
            return ["🧥 Жакет", "👗 Платье или блузка + брюки", "👠 Лодочки"]
        return ["🧥 Пиджак", "👔 Рубашка", "👞 Туфли"]
    
    elif style == "casual":
        if gender == "female":
            return ["🧥 Кардиган или свитшот", "👖 Джинсы", "👟 Кроссовки"]
        return ["🧥 Толстовка", "👖 Джинсы", "👟 Кеды"]
    
    elif style == "fun":
        return ["👕 Футболка с мемом", "🧥 Яркая ветровка", "👟 Необычные кроссовки"]
    
    return ["🧥 Лёгкая куртка", "👖 Джинсы", "👟 Кроссовки"]


# === Тепло (18-25) ===
def get_warm_outfit(gender: str, style: str) -> list:
    if style == "formal":
        if gender == "female":
            return ["👗 Лёгкое платье или блузка + юбка", "👠 Туфли", "👜 Небольшая сумка"]
        return ["👔 Рубашка (можно без пиджака)", "👖 Лёгкие брюки", "👞 Лоферы"]
    
    elif style == "casual":
        if gender == "female":
            return ["👕 Топ или футболка", "👖 Джинсы или юбка", "👟 Кеды или сандалии"]
        return ["👕 Футболка или поло", "👖 Шорты или джинсы", "👟 Кроссовки"]
    
    elif style == "fun":
        return ["👕 Гавайская рубашка", "🩳 Смешные шорты", "🩴 Яркие шлёпки"]
    
    return ["👕 Футболка", "👖 Лёгкие брюки", "👟 Удобная обувь"]


# === Жарко (25+) ===
def get_hot_outfit(gender: str, style: str) -> list:
    if style == "formal":
        if gender == "female":
            return ["👗 Лёгкое платье из льна/хлопка", "👠 Открытые туфли", "🕶 Солнечные очки"]
        return ["👔 Рубашка с коротким рукавом", "👖 Лёгкие брюки", "👞 Мокасины"]
    
    elif style == "casual":
        if gender == "female":
            return ["👙 Топ или сарафан", "🩳 Шорты", "🩴 Сандалии"]
        return ["👕 Майка или футболка", "🩳 Шорты", "🩴 Сланцы"]
    
    elif style == "fun":
        return ["🌈 Всё самое яркое!", "🩳 Шорты с пальмами", "🩴 Смешные тапки"]
    
    return ["👕 Лёгкая футболка", "🩳 Шорты", "🩴 Сандалии"]