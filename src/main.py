from datetime import datetime

from src.config import ARTICLES
from src.parser import parse_html
from src.filters import filter_listings
from src.data_exporter import save_results_to_files


def create_status_row(
    article_code: str,
    query: str,
    status: str,
) -> dict:
    """
    Создает строку результата для случаев,
    когда объявления не найдены или произошла ошибка
    """

    return {
        "article": article_code,
        "search_query": query,
        "title": status,
        "price": None,
        "location": None,
        "condition": None,
        "url": None,
        "rank": None,
        "checked_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
    }


def main():
    all_results = []

    for article in ARTICLES:
        article_code = article["code"]
        query = article_code
        mock_file = article["mock_file"]

        print("=" * 60)
        print(f"Артикул: {article_code}")

        # 1. --------Получение HTML--------

        if not mock_file.exists():
            print(f"Ошибка: файл не найден: {mock_file}")

            all_results.append(
                create_status_row(
                    article_code=article_code,
                    query=query,
                    status="ошибка",
                )
            )

            continue

        try:
            html = mock_file.read_text(
                encoding="utf-8"
            )

        except OSError as error:
            print(f"Ошибка чтения файла: {error}")

            all_results.append(
                create_status_row(
                    article_code=article_code,
                    query=query,
                    status="ошибка",
                )
            )

            continue

        # 2. --------Парсинг HTML--------

        listings = parse_html(
            html=html,
            article_code=article_code,
            query=query,
        )

        print(f"Найдено: {len(listings)}")

        # 3. --------Вообще нет карточек--------

        if not listings:
            print("Объявления не найдены.")

            all_results.append(
                create_status_row(
                    article_code=article_code,
                    query=query,
                    status="не найдено",
                )
            )

            continue

        # 4. --------Фильтрация объявлений--------

        filtered = filter_listings(listings)

        print(
            f"После фильтрации: {len(filtered)}"
        )

        # 5. --------После фильтрации ничего не осталось--------

        if not filtered:
            print(
                "Подходящих объявлений не найдено."
            )

            all_results.append(
                create_status_row(
                    article_code=article_code,
                    query=query,
                    status="не найдено",
                )
            )

            continue

        # 6. --------Добавление ранга и даты проверки--------

        checked_at = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        for index, listing in enumerate(
            filtered,
            start=1,
        ):
            listing["rank"] = index
            listing["checked_at"] = checked_at

            all_results.append(listing)

            print()
            print(f"#{index}")
            print(f"ID:        {listing['item_id']}")
            print(f"Название:  {listing['title']}")
            print(f"Цена:      {listing['price']}")
            print(f"Город:     {listing['locality']}")
            print(f"Регион:    {listing['region']}")
            print(f"Состояние: {listing['condition']}")

    # 7. --------Экспорт--------

    save_results_to_files(all_results)


if __name__ == "__main__":
    main()
