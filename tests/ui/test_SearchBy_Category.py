import re

import pytest
from playwright.sync_api import Page, expect

from config.settings import settings
from pages import AccountPage, LoginPage, HomePage, account_page
from pages.handtools_page import HandToolsPage
from test_data import INVALID_LOGINS

pytestmark = pytest.mark.ui

def test_handstools(customer_page:Page):

    account_page = AccountPage(customer_page).open()
    handstools_page = HandToolsPage(customer_page)
    handstools_page.verify_handstools_category()
