import pytest


@pytest.fixture
def listing_factory():
    """Фабрика тестовых объявлений для тестов фильтрации"""

    def make_listing(
        item_id: str = "123",
        price: int | None = 1000,
        region: str | None = "Москва",
        condition: str | None = "Новое",
    ) -> dict:
        return {
            "item_id": item_id,
            "article": "223112R020",
            "search_query": "223112R020 Прокладка головки блока цилиндра",
            "title": f"Прокладка головки блока цилиндра {item_id}",
            "price": price,
            "locality": "Москва",
            "region": region,
            "condition": condition,
            "url": f"/moskva/test_{item_id}",
        }

    return make_listing


@pytest.fixture
def listing_html():
    """Минимальная HTML-заглушка для тестов parser.py"""

    return """
<script>
{
    "loaderData": {
        "data": {
            "catalog": {
                "items": [
                    {
                        "id": "123456",
                        "iva": {
                            "GeoStep": [
                                {
                                    "payload": {
                                        "geoForItems": {
                                            "addressLocality": "Москва"
                                        }
                                    }
                                }
                            ]
                        }
                    }
                ]
            }
        }
    }
}
</script>

<div data-marker="item" data-item-id="123456">
    <a
        data-marker="item-title"
        href="/moskva/zapchasti/test_123456"
    >
        Прокладка ГБЦ 223112R020
    </a>

    <meta itemprop="price" content="2750">

    <div data-marker="item-location">
        Москва
    </div>

    <div data-marker="iva-item/2969">
        Новое
    </div>
</div>
"""