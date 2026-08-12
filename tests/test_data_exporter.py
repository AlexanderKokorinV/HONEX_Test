from openpyxl import load_workbook

from src.data_exporter import save_results_to_files


def test_save_results_to_files_creates_excel_and_csv(tmp_path):
    """Проверяет создание Excel и CSV с результатами парсинга."""
    results = [
        {
            "article": "223112R020",
            "search_query": "223112R020",
            "title": "Прокладка ГБЦ Hyundai-Kia 223112R020",
            "price": 2750,
            "location": "Москва",
            "condition": "Новое",
            "url": "https://www.avito.ru/moskva/test_123",
            "rank": 1,
            "checked_at": "2026-08-12 20:14:04",
        }
    ]

    excel_path = tmp_path / "result.xlsx"
    csv_path = tmp_path / "result.csv"

    save_results_to_files(
        results=results,
        excel_path=str(excel_path),
        csv_path=str(csv_path),
    )

    assert excel_path.exists()
    assert csv_path.exists()


def test_excel_contains_required_columns_and_hyperlink(tmp_path):
    """Проверяет колонки Excel и наличие кликабельной ссылки."""
    results = [
        {
            "article": "223112R020",
            "search_query": "223112R020",
            "title": "Прокладка ГБЦ Hyundai-Kia 223112R020",
            "price": 2750,
            "location": "Москва",
            "condition": "Новое",
            "url": "https://www.avito.ru/moskva/test_123",
            "rank": 1,
            "checked_at": "2026-08-12 20:14:04",
        }
    ]

    excel_path = tmp_path / "result.xlsx"
    csv_path = tmp_path / "result.csv"

    save_results_to_files(
        results=results,
        excel_path=str(excel_path),
        csv_path=str(csv_path),
    )

    workbook = load_workbook(excel_path)
    worksheet = workbook.active

    expected_columns = [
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

    actual_columns = [
        cell.value
        for cell in worksheet[1]
    ]

    assert actual_columns == expected_columns

    url_cell = worksheet.cell(
        row=2,
        column=7,
    )

    assert url_cell.value == (
        "https://www.avito.ru/moskva/test_123"
    )

    assert url_cell.hyperlink is not None
    assert url_cell.hyperlink.target == (
        "https://www.avito.ru/moskva/test_123"
    )


def test_csv_contains_required_columns_and_data(tmp_path):
    """Проверяет колонки CSV и сохранение данных результата."""
    results = [
        {
            "article": "223112R020",
            "search_query": "223112R020",
            "title": "Прокладка ГБЦ Hyundai-Kia 223112R020",
            "price": 2750,
            "location": "Москва",
            "condition": "Новое",
            "url": "https://www.avito.ru/moskva/test_123",
            "rank": 1,
            "checked_at": "2026-08-12 20:14:04",
        }
    ]

    excel_path = tmp_path / "result.xlsx"
    csv_path = tmp_path / "result.csv"

    save_results_to_files(
        results=results,
        excel_path=str(excel_path),
        csv_path=str(csv_path),
    )

    csv_text = csv_path.read_text(
        encoding="utf-8-sig"
    )

    assert "искомый артикул" in csv_text
    assert "поисковый запрос" in csv_text
    assert "заголовок" in csv_text
    assert "цена" in csv_text
    assert "город или регион" in csv_text
    assert "состояние товара" in csv_text
    assert "ссылка на объявление" in csv_text
    assert "место по цене среди отобранных объявлений" in csv_text
    assert "дата и время проверки" in csv_text

    assert "223112R020" in csv_text
    assert "Прокладка ГБЦ Hyundai-Kia 223112R020" in csv_text
    assert "2750" in csv_text