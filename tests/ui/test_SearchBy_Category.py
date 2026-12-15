"""Filter the product list by each category and check the results.

The product cards don't show a category, so each test checks two things:
  1. The server sent back only products from the chosen category (or its sub-categories).
  2. The page shows exactly the products the server sent back.
"""
import pytest
from playwright.sync_api import Page, expect

from pages import HomePage
from test_data import CATEGORY_TREE, MAIN_CATEGORIES, SUB_CATEGORIES

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("category", SUB_CATEGORIES)
def test_filter_by_sub_category(page: Page, category: str):
    home = HomePage(page).open()

    products = home.filter_by_category(category)

    # 1. Every product the server returned belongs to this category
    wrong = [p["name"] for p in products if p["category"]["name"] != category]
    assert not wrong, f"Products not in '{category}': {wrong}"

    # 2. The page shows exactly those products (or the "no results" message)
    expected_names = sorted(p["name"] for p in products)
    if expected_names:
        assert sorted(home.visible_product_names()) == expected_names
    else:
        expect(home.no_results).to_be_visible()


@pytest.mark.parametrize("main_category", MAIN_CATEGORIES)
def test_filter_by_main_category(page: Page, main_category: str):
    home = HomePage(page).open()

    products = home.filter_by_category(main_category)

    allowed = CATEGORY_TREE[main_category]   # its sub-categories, from the JSON file
    assert products, f"Expected products for '{main_category}', got none"
    wrong = [f"{p['name']} ({p['category']['name']})" for p in products
             if p["category"]["name"] not in allowed]
    assert not wrong, f"Products outside '{main_category}': {wrong}"
    assert sorted(home.visible_product_names()) == sorted(p["name"] for p in products)
