import json
import os
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup


def extract_geo_data(html: str) -> dict[str, str]:
    """Извлекает соответствие ID объявления и города из JSON-данных Avito"""

    soup = BeautifulSoup(html, "html.parser") # Преобразование HTML-строки в структурированный объект для поиска

    for script in soup.find_all("script"): # Поиск нужного скрипта (фильтрация)
        script_text = script.string

        if not script_text:
            continue

        # Поиск основного JSON Avito с данными каталога
        if '"loaderData"' not in script_text:
            continue

        try:
            data = json.loads(script_text) # Преобразование обычного текста скрипта в структурированный словарь Python

        except json.JSONDecodeError:
            continue

        try:
            items = data["loaderData"]["data"]["catalog"]["items"] # Переход к списку самих объявлений (items)
        except (KeyError, TypeError):
            continue

        geo_data = {}

        # Сбор городов по каждому объявлению
        for item in items:
            item_id = item.get("id")

            if not item_id:
                continue

            iva = item.get("iva", {})
            geo_steps = iva.get("GeoStep", [])

            if not geo_steps:
                continue

            payload = geo_steps[0].get("payload", {})
            geo_for_items = payload.get("geoForItems", {})

            locality = geo_for_items.get("addressLocality")

            if locality:
                geo_data[str(item_id)] = locality

        return geo_data

    return {}


def get_region(
    locality: str | None,
    url: str | None,
) -> str | None:
    """
    Определяет регион объявления по городу и URL.

    Москва определяется по городу.
    Московская область — по URL Avito.
    """

    if locality:
        locality_lower = locality.strip().lower()

        if locality_lower == "москва":
            return "Москва"

    if url:
        path = urlparse(url).path.lower()

        if path.startswith("/moskovskaya_oblast_"):
            return "Московская область"

        if path.startswith("/balashiha/"):
            return "Московская область"

        if path.startswith("/olgino/"):
            return "Московская область"

    return None


def parse_html(
    html: str,
    article_code: str,
    query: str,
) -> list[dict]:
    """Извлекает объявления из HTML-страницы Avito"""

    soup = BeautifulSoup(html, "html.parser")

    # Структурированные геоданные Avito
    geo_data = extract_geo_data(html)

    cards = soup.select('[data-marker="item"]')

    parsed_items = []

    for card in cards:

        # --------Заголовок--------

        title_element = card.select_one('[data-marker="item-title"]')

        if not title_element:
            continue

        title = title_element.get_text(
            " ",
            strip=True,
        )

        # --------URL--------

        relative_url = title_element.get("href")

        url = (
            urljoin(
                "https://www.avito.ru",
                relative_url,
            )
            if relative_url
            else None
        )

        # --------ID объявления--------

        item_id = card.get("data-item-id") or card.get("id") or url

        # --------Город--------

        locality = geo_data.get(str(item_id))

        # --------Регион--------

        region = get_region(
            locality=locality,
            url=url,
        )

        # --------Цена--------

        price_element = card.select_one('meta[itemprop="price"]')

        price = None

        if price_element:
            price_value = price_element.get("content")

            if price_value:
                try:
                    parsed_price = int(price_value)

                    # Avito использует price=0 для случаев,
                    # когда фактическая цена не указана
                    if parsed_price > 0:
                        price = parsed_price

                except (ValueError, TypeError):
                    price = None

        # --------Локация--------

        location_element = card.select_one('[data-marker="item-location"]')

        location = (
            location_element.get_text(
                " ",
                strip=True,
            )
            if location_element
            else None
        )

        # --------Состояние--------

        condition_element = card.select_one('[data-marker="iva-item/2969"]') # Находит нужный тег на странице

        condition = (
            condition_element.get_text( # Возвращает текст
                " ",
                strip=True,
            )
            if condition_element
            else None
        )

        # --------Результат--------

        parsed_items.append(
            {
                "item_id": item_id,
                "article": article_code,
                "search_query": query,
                "title": title,
                "price": price,
                "location": location,
                "locality": locality,
                "region": region,
                "condition": condition,
                "url": url,
            }
        )

    return parsed_items
