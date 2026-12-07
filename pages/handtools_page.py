import re
from sys import path

from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

from pages.base_page import BasePage
from pages.login_page import LoginPage


class HandToolsPage(BasePage):
    path = "category/hand-tools"


    def __init__(self, page: Page):
        super().__init__(page)
        self.page_title = page.get_by_test_id("page-title")
        self.categories_button = page.get_by_role("button").filter(has_text="Categories")
        self.handstools_dropdown = page.get_by_test_id("nav-hand-tools")
        self.page_load_element =page.get_by_test_id("page-title").filter(has_text="Hand Tools")



    def verify_handstools_category(self):
        self.categories_button.click()
        self.handstools_dropdown.click()
        self.expect_loaded(self.path,self.page_load_element)



