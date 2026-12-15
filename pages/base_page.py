"""Shared parts of every page: opening it, and the header (cart badge, menu).

Toolshop marks its elements with `data-test` attributes, and conftest.py tells
Playwright to use that attribute, so `get_by_test_id("email")` finds
`<input data-test="email">`. These locators survive styling changes.
"""
import re

from playwright.sync_api import Page, expect


class BasePage:
    path = "/"

    def __init__(self, page: Page):
        self.page = page
        # Header elements, available on every page
        self.nav_cart = page.get_by_test_id("nav-cart")
        self.cart_quantity = page.get_by_test_id("cart-quantity")
        self.user_menu = page.get_by_test_id("nav-menu")
        self.nav_menu = page.locator("xpath=//li[contains(@class,'nav-item')]")

    def open(self):
        self.page.goto(self.path)
        return self

    def go_to_cart(self):
        self.nav_cart.click()

    #Helper method to verify page is loaded by providing the url and element
    def expect_loaded(self,url_fragment,page_load_element):

        expect(self.page).to_have_url(re.compile(re.escape(url_fragment)))
        expect(page_load_element).to_be_visible()
        return self

    # Method to click menu
    def go_to_menu(self,menu_item:str):
        parent_menu = self.nav_menu
        self.nav_menu.locator(f"xpath=.//a[contains(text(),'{menu_item}')]").click()
