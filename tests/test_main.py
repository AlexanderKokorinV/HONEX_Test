from src import main as main_module


def test_main_processes_successful_article(tmp_path, monkeypatch):
    """Проверяет успешную обработку артикула и передачу результатов на экспорт."""
    mock_file = tmp_path / "mock.html"
    mock_file.write_text("<html></html>", encoding="utf-8")

    listings = [
        {
            "item_id": "123",
            "article": "223112R020",
            "search_query": "223112R020 Прокладка головки блока цилиндра",
            "title": "Прокладка головки блока цилиндра",
            "price": 1000,
            "locality": "Москва",
            "region": "Москва",
            "condition": "Новое",
            "url": "https://www.avito.ru/test",
        }
    ]

    monkeypatch.setattr(
        main_module,
        "ARTICLES",
        [
            {
                "code": "223112R020",
                "name": "Прокладка головки блока цилиндра",
                "mock_file": mock_file,
            }
        ],
    )

    monkeypatch.setattr(
        main_module,
        "parse_html",
        lambda **kwargs: listings.copy(),
    )

    monkeypatch.setattr(
        main_module,
        "filter_listings",
        lambda items: items,
    )

    exported_results = []

    def fake_save_results(results):
        exported_results.extend(results)

    monkeypatch.setattr(
        main_module,
        "save_results_to_files",
        fake_save_results,
    )

    main_module.main()

    assert len(exported_results) == 1
    assert exported_results[0]["article"] == "223112R020"
    assert exported_results[0]["rank"] == 1
    assert "checked_at" in exported_results[0]


def test_main_handles_missing_mock_file(tmp_path, monkeypatch):
    """Проверяет обработку отсутствующего mock-файла."""
    missing_file = tmp_path / "missing.html"

    monkeypatch.setattr(
        main_module,
        "ARTICLES",
        [
            {
                "code": "223112R020",
                "name": "Прокладка головки блока цилиндра",
                "mock_file": missing_file,
            }
        ],
    )

    exported_results = []

    monkeypatch.setattr(
        main_module,
        "save_results_to_files",
        lambda results: exported_results.extend(results),
    )

    main_module.main()

    assert len(exported_results) == 1
    assert exported_results[0]["article"] == "223112R020"
    assert exported_results[0]["title"] == "ошибка"


def test_main_handles_read_error(monkeypatch):
    """Проверяет обработку ошибки чтения mock-файла."""

    class BrokenMockFile:
        def exists(self):
            return True

        def read_text(self, encoding="utf-8"):
            raise OSError("Ошибка чтения")

    monkeypatch.setattr(
        main_module,
        "ARTICLES",
        [
            {
                "code": "223112R020",
                "name": "Прокладка головки блока цилиндра",
                "mock_file": BrokenMockFile(),
            }
        ],
    )

    exported_results = []

    monkeypatch.setattr(
        main_module,
        "save_results_to_files",
        lambda results: exported_results.extend(results),
    )

    main_module.main()

    assert len(exported_results) == 1
    assert exported_results[0]["article"] == "223112R020"
    assert exported_results[0]["title"] == "ошибка"


def test_main_handles_no_listings(tmp_path, monkeypatch):
    """Проверяет обработку ситуации, когда объявления не найдены."""
    mock_file = tmp_path / "mock.html"
    mock_file.write_text("<html></html>", encoding="utf-8")

    monkeypatch.setattr(
        main_module,
        "ARTICLES",
        [
            {
                "code": "223112R020",
                "name": "Прокладка головки блока цилиндра",
                "mock_file": mock_file,
            }
        ],
    )

    monkeypatch.setattr(
        main_module,
        "parse_html",
        lambda **kwargs: [],
    )

    exported_results = []

    monkeypatch.setattr(
        main_module,
        "save_results_to_files",
        lambda results: exported_results.extend(results),
    )

    main_module.main()

    assert len(exported_results) == 1
    assert exported_results[0]["article"] == "223112R020"
    assert exported_results[0]["title"] == "не найдено"


def test_main_handles_empty_filtered_results(tmp_path, monkeypatch):
    """Проверяет обработку ситуации, когда после фильтрации ничего не осталось."""
    mock_file = tmp_path / "mock.html"
    mock_file.write_text("<html></html>", encoding="utf-8")

    listings = [
        {
            "item_id": "123",
            "article": "223112R020",
            "search_query": "223112R020 Прокладка головки блока цилиндра",
            "title": "Прокладка головки блока цилиндра",
            "price": 1000,
            "locality": "Киров",
            "region": None,
            "condition": "Новое",
            "url": "https://www.avito.ru/test",
        }
    ]

    monkeypatch.setattr(
        main_module,
        "ARTICLES",
        [
            {
                "code": "223112R020",
                "name": "Прокладка головки блока цилиндра",
                "mock_file": mock_file,
            }
        ],
    )

    monkeypatch.setattr(
        main_module,
        "parse_html",
        lambda **kwargs: listings,
    )

    monkeypatch.setattr(
        main_module,
        "filter_listings",
        lambda items: [],
    )

    exported_results = []

    monkeypatch.setattr(
        main_module,
        "save_results_to_files",
        lambda results: exported_results.extend(results),
    )

    main_module.main()

    assert len(exported_results) == 1
    assert exported_results[0]["article"] == "223112R020"
    assert exported_results[0]["title"] == "не найдено"
