import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from pages.login_page import LoginPage


class AccountPage(BasePage):
    path = "/account"

    def __init__(self, page: Page):
        super().__init__(page)
        self.page_load_element = page.get_by_test_id("nav-home").filter(has_text="Home")
        self.page_title = page.get_by_test_id("page-title")
        self.nav_menu = page.locator("[data-test=\"nav-menu\"]")
        self.sign_out = page.locator("[data-test=\"nav-sign-out\"]")



    def click_sign_out(self):
        self.nav_menu.click()
        self.sign_out.click()
        login_page = LoginPage(self.page)
        expect(self.page).to_have_url(login_page.path)
        return login_page

