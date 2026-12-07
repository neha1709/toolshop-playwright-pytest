from playwright.sync_api import Page

from pages.base_page import BasePage


class CartPage(BasePage):
    path = "/checkout"

    def __init__(self, page: Page):
        super().__init__(page)
        self.product_titles = page.get_by_test_id("product-title")
        self.proceed_button = page.get_by_test_id("proceed-1")
