import pytest

from api.toolshop_api import ToolshopApi

pytestmark = pytest.mark.api

REQUIRED_FIELDS = {"id", "name", "price"}


@pytest.mark.smoke
def test_product_list_has_valid_products(api: ToolshopApi):
    response = api.get_products()

    assert response.status == 200
    products = response.json()["data"]
    assert products, "Product list is empty"
    for product in products:
        missing = REQUIRED_FIELDS - product.keys()
        assert not missing, f"Product {product.get('id')} is missing {missing}"
        assert float(product["price"]) > 0, f"{product['name']} has a non-positive price"


def test_product_list_is_paged(api: ToolshopApi):
    body = api.get_products(page=1).json()

    assert body["current_page"] == 1
    assert body["last_page"] >= 1


def test_get_single_product_matches_list(api: ToolshopApi, buyable_product: dict):
    response = api.get_product(buyable_product["id"])

    assert response.status == 200
    product = response.json()
    assert product["name"] == buyable_product["name"]
    assert float(product["price"]) == float(buyable_product["price"])


def test_unknown_product_returns_404(api: ToolshopApi):
    assert api.get_product("does-not-exist").status == 404


@pytest.mark.parametrize("term", ["pliers", "hammer"])
def test_search_returns_only_matching_products(api: ToolshopApi, term: str):
    response = api.search_products(term)

    assert response.status == 200
    names = [product["name"] for product in api.items(response.json())]
    assert names, f"No results for '{term}'"
    assert all(term.lower() in name.lower() for name in names), names
