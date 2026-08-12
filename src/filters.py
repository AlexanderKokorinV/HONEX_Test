from src.config import TOP_ITEMS_COUNT


ALLOWED_REGIONS = {
    "Москва",
    "Московская область",
}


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
    seen_ids = set()

    for listing in listings:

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

    filtered.sort(
        key=lambda listing: listing["price"]
    )

    # 6. --------TOP-5--------

    return filtered[:TOP_ITEMS_COUNT]