import pytest
from playwright.sync_api import Page, expect

from pages import CartPage, ProductPage

pytestmark = pytest.mark.ui


@pytest.mark.smoke

def test_add_product_to_cart(page: Page, buyable_product: dict):
    # The product is picked through the API (see conftest.py), not hard-coded.
    product_page = ProductPage(page).open_product(buyable_product["id"])

    product_page.add_to_cart()

    expect(product_page.cart_quantity).to_have_text("1")
    product_page.go_to_cart()
    expect(CartPage(page).product_titles.first).to_contain_text(buyable_product["name"])


def test_add_several_of_one_product(page: Page, buyable_product: dict):
    product_page = ProductPage(page).open_product(buyable_product["id"])

    product_page.add_to_cart(quantity=3)

    expect(product_page.cart_quantity).to_have_text("3")
