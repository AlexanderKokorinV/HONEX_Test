from src.filters import filter_listings


def test_filter_keeps_moscow_and_moscow_region(listing_factory):
    """Оставляет только объявления из Москвы и Московской области"""
    listings = [
        listing_factory(
            item_id="1",
            price=1000,
            region="Москва",
        ),
        listing_factory(
            item_id="2",
            price=2000,
            region="Московская область",
        ),
        listing_factory(
            item_id="3",
            price=3000,
            region="Кировская область",
        ),
    ]

    result = filter_listings(listings)

    assert len(result) == 2
    assert {item["item_id"] for item in result} == {"1", "2"}


def test_filter_keeps_only_new_items(listing_factory):
    """Оставляет только объявления с состоянием Новое"""
    listings = [
        listing_factory(
            item_id="1",
            price=1000,
            condition="Новое",
        ),
        listing_factory(
            item_id="2",
            price=2000,
            condition="Б/у",
        ),
    ]

    result = filter_listings(listings)

    assert len(result) == 1
    assert result[0]["item_id"] == "1"


def test_filter_removes_listings_without_price(listing_factory):
    """Проверяет, что объявления без числовой цены исключаются"""
    listings = [
        listing_factory(
            item_id="1",
            price=1000,
        ),
        listing_factory(
            item_id="2",
            price=None,
        ),
    ]

    result = filter_listings(listings)

    assert len(result) == 1
    assert result[0]["item_id"] == "1"


def test_filter_removes_duplicates(listing_factory):
    """Удаляет объявления с повторяющимся ID"""
    listings = [
        listing_factory(
            item_id="123",
            price=1000,
        ),
        listing_factory(
            item_id="123",
            price=2000,
        ),
        listing_factory(
            item_id="456",
            price=3000,
        ),
    ]

    result = filter_listings(listings)

    assert len(result) == 2
    assert [item["item_id"] for item in result] == [
        "123",
        "456",
    ]


def test_filter_sorts_by_price(listing_factory):
    """Сортирует объявления по возрастанию цены"""
    listings = [
        listing_factory(item_id="1", price=5000),
        listing_factory(item_id="2", price=1000),
        listing_factory(item_id="3", price=3000),
    ]

    result = filter_listings(listings)

    assert [item["price"] for item in result] == [
        1000,
        3000,
        5000,
    ]


def test_filter_returns_top_five(listing_factory):
    listings = [
        listing_factory(
            item_id=str(index),
            price=index * 1000,
        )
        for index in range(1, 8)
    ]

    result = filter_listings(listings)

    assert len(result) == 5

    assert [item["price"] for item in result] == [
        1000,
        2000,
        3000,
        4000,
        5000,
    ]
