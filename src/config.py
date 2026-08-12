from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

MOCKS_DIR = BASE_DIR / "mocks"


ARTICLES = [
    {
        "code": "223112R020",
        "name": "Прокладка головки блока цилиндра",
        "mock_file": MOCKS_DIR / "test_article_1.html",
    },
    {
        "code": "233002F700",
        "name": "Балансирный вал в сборе",
        "mock_file": MOCKS_DIR / "test_article_2.html",
    },
]


AVITO_BASE_URL = "https://www.avito.ru"

AVITO_PARAMS = {
    "f": "ASgBAgICAUSIAsgL",
    "s": "104",
}


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
}


TOP_ITEMS_COUNT = 5
REQUEST_TIMEOUT = 10