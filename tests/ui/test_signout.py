import re

import pytest
from playwright.sync_api import Page, expect

from config.settings import settings
from pages import AccountPage, LoginPage, HomePage
from test_data import INVALID_LOGINS

pytestmark = pytest.mark.ui

def test_signout(logged_in_page:Page):

    account_page = AccountPage(logged_in_page)
    account_page.click_sign_out()

