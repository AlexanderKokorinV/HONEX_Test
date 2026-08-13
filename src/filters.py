from src.config import TOP_ITEMS_COUNT
import re

ALLOWED_REGIONS = { # Множество разрешенных регионов
    "Москва",
    "Московская область",
}


def normalize_text(text: str | None) -> str:
    """Нормализует текст для проверки релевантности."""

    if not text:
        return ""

    text = text.lower().replace("ё", "е")
    text = re.sub(r"[^а-яa-z0-9]+", " ", text)

    return " ".join(text.split())

def is_relevant_listing(listing: dict) -> bool:
    query = normalize_text(
        listing.get("search_query")
    )

    title = normalize_text(
        listing.get("title")
    )

    if not query or not title:
        return False

    query_parts = query.split(maxsplit=1)

    if len(query_parts) < 2:
        return False

    name = query_parts[1]
    name_words = name.split()

    if len(name_words) < 2:
        return False

    # Первые два слова — основной предмет.
    first_word = name_words[0]
    second_word = name_words[1]

    # Для "балансирный" допускаем "балансировочный".
    first_word_matches = (
        first_word in title
        or (
            first_word == "балансирный"
            and "балансировочный" in title
        )
    )

    if not first_word_matches:
        return False

    if second_word not in title:
        return False

    # Не принимаем "блок балансировочных валов".
    if "блок балансировочных валов" in title:
        return False

    if "блок балансирных валов" in title:
        return False

    return True

def filter_listings(listings: list[dict]) -> list[dict]:
    """
    Фильтрует объявления согласно требованиям тестового задания:

    1. Только новое состояние товара.
    2. Только Москва и Московская область.
    3. Только объявления с числовой ценой.
    4. Удаляет дубли объявлений.
    5. Сортирует по возрастанию цены.
    6. Оставляет TOP_ITEMS_COUNT самых дешёвых объявлений.
    """

    filtered = []
    seen_ids = set() # Множество для хранения ID объявлений, чтобы отлавливать повторы (дубликаты).


    for listing in listings: # Проверка каждого объявления

        if not is_relevant_listing(listing):
            continue

        # 1. --------Состояние товара--------

        if listing.get("condition") != "Новое":
            continue

        # 2. --------Регион--------

        if listing.get("region") not in ALLOWED_REGIONS:
            continue

        # 3. --------Числовая цена--------

        price = listing.get("price")

        if not isinstance(price, (int, float)):
            continue

        # 4. --------Избавление от дубликатов--------

        item_id = listing.get("item_id")

        if item_id in seen_ids:
            continue

        seen_ids.add(item_id)

        filtered.append(listing)

    # 5. --------Сортировка по цене--------

    filtered.sort(key=lambda listing: listing["price"])

    # 6. --------TOP-5--------

    return filtered[:TOP_ITEMS_COUNT]
