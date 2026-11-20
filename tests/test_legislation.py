from legal.legislation import LEGISLATION, search_legal_provisions


def test_legislation_contains_eight_provisions():
    assert len(LEGISLATION) == 8


def test_article_632_exists():
    assert "632" in LEGISLATION


def test_search_payment_returns_article_903():
    results = search_legal_provisions("payment")

    article_numbers = [
        provision["article"]
        for provision in results
    ]

    assert "903" in article_numbers


def test_search_price_returns_article_632():
    results = search_legal_provisions("price")

    article_numbers = [
        provision["article"]
        for provision in results
    ]

    assert "632" in article_numbers


def test_search_unknown_keyword_returns_empty_list():
    results = search_legal_provisions("spaceship")

    assert results == []
