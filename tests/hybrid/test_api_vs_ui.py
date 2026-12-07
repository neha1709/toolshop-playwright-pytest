"""Hybrid tests: get the expected data from the API, then check the browser shows it.

This catches a whole class of bugs that UI-only or API-only tests miss:
the backend is right but the screen shows the wrong thing (or the other way round).
"""
import pytest
from playwright.sync_api import Page, expect

from api.toolshop_api import ToolshopApi
from pages import HomePage, ProductPage

pytestmark = pytest.mark.hybrid


@pytest.mark.smoke
@pytest.mark.parametrize("index", [0, 1, 2])
def test_product_page_matches_api(page: Page, api: ToolshopApi, index: int):
    product = api.list_products()[index]

    product_page = ProductPage(page).open_product(product["id"])

    expect(product_page.name).to_have_text(product["name"])
    expect(product_page.price).to_contain_text(f"{float(product['price']):.2f}")


def test_ui_search_matches_api_search(page: Page, api: ToolshopApi):
    term = "pliers"
    api_names = sorted(p["name"] for p in api.items(api.search_products(term).json()))

    ui_names = sorted(HomePage(page).open().search(term).visible_product_names())

    assert ui_names == api_names
