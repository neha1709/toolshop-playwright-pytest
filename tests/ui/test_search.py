import pytest
from playwright.sync_api import Page, expect

from pages import HomePage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
@pytest.mark.parametrize("term", ["pliers", "hammer"])
def test_search_shows_only_matching_products(customer_page, term: str):
    home = HomePage(customer_page).open()

    home.search(term)

    names = home.visible_product_names()
    assert names, f"Expected results for '{term}', got none"
    not_matching = [name for name in names if term.lower() not in name.lower()]
    assert not not_matching, f"Products not matching '{term}': {not_matching}"


def test_search_with_no_match_shows_no_products(customer_page):
    home = HomePage(customer_page).open()

    home.search("xyz-no-such-tool-123")

    expect(home.product_names).to_have_count(0)
