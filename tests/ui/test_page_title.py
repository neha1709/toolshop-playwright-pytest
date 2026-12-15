import re
from email.mime import base

import pytest
from pip._internal.models import link
from playwright.sync_api import Page, expect

from config import settings
from pages import LoginPage, HomePage
from pages.contact_page import ContactPage

@pytest.mark.smoke
def test_page_title(page:Page):
    homepage = HomePage(page).open()
    expect (homepage.page).to_have_title(re.compile("Practice Software Testing"))

@pytest.mark.smoke
def test_contact_info(page:Page):
    homepage = HomePage(page).open()
    ContactPage(page).go_to_contact()

@pytest.mark.skip(reason="not critical")
def test_product_count(page: Page, home:HomePage):
    home.verify_product_count(9)

@pytest.mark.xfail(reason="known bug")
def test_product_name_list(page: Page):
    homepage = HomePage(page).open()
    product_name_list= homepage.visible_product_names()
    product_price_list = homepage.visible_product_price()

    homepage.verify_product_name_price_has_value(product_name_list,product_price_list)


@pytest.mark.parametrize("item, url",[("nav-contact","/contact"),("nav-sign-in","/auth/login"),("nav-home","/")])
def test_nav_menu(page: Page,item,url   ):
    HomePage(page).open()
    menu_item = page.get_by_test_id(item)
    menu_item.click()
    expect(page).to_have_url(re.compile(url))
