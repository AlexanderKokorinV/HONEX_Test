from src.parser import parse_html


def test_parse_html_extracts_listing(listing_html):
    """Проверяет извлечение основных данных объявления из HTML"""
    result = parse_html(
        html=listing_html,
        article_code="223112R020",
        query="223112R020",
    )

    assert len(result) == 1

    listing = result[0]

    assert listing["item_id"] == "123456"
    assert listing["article"] == "223112R020"
    assert listing["title"] == "Прокладка ГБЦ 223112R020"
    assert listing["price"] == 2750
    assert listing["locality"] == "Москва"
    assert listing["region"] == "Москва"
    assert listing["condition"] == "Новое"
    assert listing["url"] == "https://www.avito.ru/moskva/zapchasti/test_123456"
