import random


ADS_LIST = [
    "🛍 *Wildberries* — куртки со скидкой до 50%!\n👉 wildberries.ru",
    "🛍 *Lamoda* — новая коллекция уже в продаже!\n👉 lamoda.ru",
    "🛍 *OZON* — обувь на любую погоду!\n👉 ozon.ru/category/obuv",
]


def get_ad() -> str:
    return random.choice(ADS_LIST)