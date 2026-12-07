import re

import pytest
from playwright.sync_api import Page, expect

from config.settings import settings
from pages import AccountPage, LoginPage, HomePage, account_page
from pages.contact_page import ContactPage
from pages.handtools_page import HandToolsPage
from test_data import CONTACT_INFO

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("contactinfo", CONTACT_INFO)

def test_contact_form(customer_page:Page,contactinfo:dict):

    account_page = AccountPage(customer_page).open()
    contact_page = ContactPage(customer_page)
    contact_page.submit_contact_form(contactinfo["first_name"], contactinfo["last_name"], contactinfo["email"], contactinfo["subject"], contactinfo["message"])
