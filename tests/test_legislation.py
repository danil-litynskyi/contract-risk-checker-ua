from legal.legislation import LEGISLATION, search_legal_provisions
from legal.legislation import get_provisions_for_categories
from legal.legislation import get_relevant_articles


def test_legislation_contains_twelve_provisions():
    assert len(LEGISLATION) == 12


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


def test_article_623_exists():
    assert "623" in LEGISLATION


def test_article_651_exists():
    assert "651" in LEGISLATION


def test_article_907_exists():
    assert "907" in LEGISLATION


def test_damages_category_includes_article_614():
    articles = get_relevant_articles("damages")

    assert "614" in articles


def test_search_termination_returns_relevant_articles():
    results = search_legal_provisions("розірвання договору")

    article_numbers = {
        provision["article"]
        for provision in results
    }

    assert "651" in article_numbers
    assert "907" in article_numbers


def test_search_damages_returns_article_623():
    results = search_legal_provisions("відшкодування збитків")

    article_numbers = {
        provision["article"]
        for provision in results
    }

    assert "623" in article_numbers


def test_get_provisions_for_categories_removes_duplicates():
    provisions = get_provisions_for_categories(
        ["service_scope", "performance"]
    )

    article_numbers = [
        provision["article"]
        for provision in provisions
    ]

    assert len(article_numbers) == len(set(article_numbers))
    assert "901" in article_numbers
    assert len(article_numbers) == 4
