import pandas as pd
from openpyxl import load_workbook


def save_results_to_files(
    results: list[dict],
    excel_path: str = "result.xlsx",
    csv_path: str = "result.csv",
) -> None:
    """
    Сохраняет результаты парсинга в Excel и CSV.

    Внутренние названия полей преобразуются в названия
    колонок из тестового задания.
    """

    # Соответствие внутренних полей программы требованиям ТЗ.
    columns_mapping = {
        "article": "искомый артикул",
        "search_query": "поисковый запрос",
        "title": "заголовок",
        "price": "цена",
        "location": "город или регион",
        "condition": "состояние товара",
        "url": "ссылка на объявление",
        "rank": "место по цене среди отобранных объявлений",
        "checked_at": "дата и время проверки",
    }

    df = pd.DataFrame(results)

    # Переименование внутренних полей
    df = df.rename(columns=columns_mapping)

    # Порядок колонок в соответствии с ТЗ
    columns_order = [
        "искомый артикул",
        "поисковый запрос",
        "заголовок",
        "цена",
        "город или регион",
        "состояние товара",
        "ссылка на объявление",
        "место по цене среди отобранных объявлений",
        "дата и время проверки",
    ]

    # Даже если какой-то столбец отсутствует,
    # он будет создан с пустыми значениями.
    df = df.reindex(columns=columns_order)

    # Экспорт в Excel.
    df.to_excel(
        excel_path,
        index=False,
    )

    # Преобразование URL в гиперссылки
    workbook = load_workbook(excel_path)
    worksheet = workbook.active

    # Поиск номера колонки "ссылка на объявление"
    url_column = columns_order.index(
        "ссылка на объявление"
    ) + 1

    for row in range(2, worksheet.max_row + 1):
        cell = worksheet.cell(
            row=row,
            column=url_column,
        )

        if (
                cell.value
                and isinstance(cell.value, str)
                and cell.value.startswith("https://")
        ):
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"

    workbook.save(excel_path)


    # Экспорт в CSV
    # utf-8-sig для корректного отображения кириллицы
    df.to_csv(
        csv_path,
        index=False,
        encoding="utf-8-sig",
    )

    print(
        f"Экспорт завершён: "
        f"{excel_path}, {csv_path}"
    )