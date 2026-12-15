from playwright.sync_api import Page, expect, Response

from pages.base_page import BasePage


class HomePage(BasePage):
    path = "/"

    def __init__(self, page: Page):
        super().__init__(page)
        self.search_input = page.get_by_test_id("search-query")
        self.search_button = page.get_by_test_id("search-submit")
        self.product_names = page.get_by_test_id("product-name")
        self.categories_button = page.get_by_role("button").filter(has_text="Categories")
        self.no_results = page.get_by_test_id("no-results")
        self.filter_completed = page.get_by_test_id("filter_completed")
        self.product_price = page.get_by_test_id("product-price")


    def diropen(self):
        super().open()
        # Products load from the API after the page opens; wait for them.
        expect(self.product_names.first).to_be_visible()
        return self

    def search(self, term: str):
        # Wait for the search API call to finish, instead of a fixed sleep.
        with self.page.expect_response(lambda r: "/products/search" in r.url and r.ok):
            self.search_input.fill(term)
            self.search_button.click()
        return self

    def visible_product_names(self) -> list[str]:
        return [name.strip() for name in self.product_names.all_inner_texts()]

    def visible_product_price(self) -> list[str]:
        return [price.strip() for price in self.product_price.all_inner_texts()]

    def verify_product_count(self,expected):
        expect(self.product_names).to_have_count(expected)
        return self



    def verify_product_name_price_has_value(self,prod_name:list[str],prod_price:list[str]):
        for name in prod_name:
            assert name.strip() ,"Empty product name is found"
        for price in prod_price:
            assert price.strip() ,"Empty price is found"





    def filter_by_category(self, name: str) -> list[dict]:
        """Tick a category checkbox and return the products the server sent back."""
        checkbox = self.page.get_by_label(name, exact=True)
        with self.page.expect_response(self._is_category_filter_response) as response_info:
            checkbox.check()
        expect(self.filter_completed).to_be_visible()  # page has finished updating
        return response_info.value.json()["data"]

    @staticmethod
    def _is_category_filter_response(response: Response) -> bool:
        """True for the server's answer to a 'products in these categories' request."""
        address = response.url.split("?")[0]  # address without the ?... part
        sent_data = response.request.post_data or ""  # the newer site sends filters here
        return (
                address.endswith("/products")
                and ("by_category" in response.url or "by_category" in sent_data)
                and response.ok
        )
