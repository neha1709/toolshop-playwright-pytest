"""A small client for the Toolshop REST API.

Tests call these methods instead of building URLs by hand, so if an endpoint
changes it only needs fixing here. Uses Playwright's built-in API request
context, so no extra HTTP library is needed.
"""
from typing import Any

from playwright.sync_api import APIRequestContext, APIResponse


class ToolshopApi:
    def __init__(self, request: APIRequestContext):
        self.request = request

    # ---------- Authentication ----------
    def login(self, email: str, password: str) -> APIResponse:
        return self.request.post("/users/login", data={"email": email, "password": password})

    def get_token(self, email: str, password: str) -> str:
        response = self.login(email, password)
        assert response.ok, f"Login failed: {response.status} {response.text()}"
        return response.json()["access_token"]

    def get_me(self, token: str | None = None) -> APIResponse:
        return self.request.get("/users/me", headers=self._auth(token))

    # ---------- Products ----------
    def get_products(self, page: int = 1) -> APIResponse:
        return self.request.get("/products", params={"page": page})

    def get_product(self, product_id: str) -> APIResponse:
        return self.request.get(f"/products/{product_id}")

    def search_products(self, term: str) -> APIResponse:
        return self.request.get("/products/search", params={"q": term})

    def list_products(self, page: int = 1) -> list[dict[str, Any]]:
        """Return the list of products on one page (not the raw response)."""
        response = self.get_products(page)
        assert response.ok, f"GET /products failed: {response.status}"
        return response.json()["data"]

    def first_buyable_product(self) -> dict[str, Any]:
        """A product that is in stock and not a rental, so it can be added to the cart."""
        for product in self.list_products():
            if product.get("in_stock", True) and not product.get("is_rental", False):
                return product
        raise AssertionError("No in-stock product found on page 1")

    # ---------- Invoices (needs login) ----------
    def get_invoices(self, token: str | None = None) -> APIResponse:
        return self.request.get("/invoices", headers=self._auth(token))

    # ---------- Helpers ----------
    @staticmethod
    def _auth(token: str | None) -> dict[str, str]:
        return {"Authorization": f"Bearer {token}"} if token else {}

    @staticmethod
    def items(body: Any) -> list[dict[str, Any]]:
        """Some endpoints return a paged object ({"data": [...]}) and some a plain list."""
        return body["data"] if isinstance(body, dict) and "data" in body else body
