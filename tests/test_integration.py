import pytest

from src.config import ARTICLES
from src.filters import filter_listings
from src.parser import parse_html


@pytest.mark.parametrize(
    ("article_index", "expected_count"),
    [
        (0, 2),
        (1, 1),
    ],
)
def test_real_mocks_are_parsed_and_filtered(article_index, expected_count):
    """Проверяет полный цикл парсинга и фильтрации реального mock-файла."""
    article = ARTICLES[article_index]

    html = article["mock_file"].read_text(encoding="utf-8")

    listings = parse_html(
        html=html,
        article_code=article["code"],
        query=f'{article["code"]} {article["name"]}',
    )

    filtered = filter_listings(listings)

    assert len(listings) == 30
    assert len(filtered) == expected_count

    assert all(listing["article"] == article["code"] for listing in filtered)

    assert all(listing["condition"] == "Новое" for listing in filtered)

    assert all(
        listing["region"]
        in {
            "Москва",
            "Московская область",
        }
        for listing in filtered
    )

    assert all(isinstance(listing["price"], (int, float)) for listing in filtered)

    prices = [listing["price"] for listing in filtered]

    assert prices == sorted(prices)
