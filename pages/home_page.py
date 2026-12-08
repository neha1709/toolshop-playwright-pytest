from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class HomePage(BasePage):
    path = "/"

    def __init__(self, page: Page):
        super().__init__(page)
        self.search_input = page.get_by_test_id("search-query")
        self.search_button = page.get_by_test_id("search-submit")
        self.product_names = page.get_by_test_id("product-name")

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
