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

def test_contact_form(page:Page,contactinfo:dict):

    contact_page = ContactPage(page).open()
    field_name = contactinfo["input"]
    contact_page.submit_contact_form(field_name["first_name"], field_name["last_name"], field_name["email"], field_name["subject"], field_name["message"])
    expected = contactinfo["expected"]
    if expected.get("success"):
        expect(contact_page.success_message).to_be_visible()

    else:
        actual_errors = contact_page.get_error_messages()
        for message in expected["error_message"]:
            assert message in actual_errors


