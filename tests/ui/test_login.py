import re

import pytest
from playwright.sync_api import Page, expect

from config.settings import settings
from pages import AccountPage, LoginPage
from test_data import INVALID_LOGINS

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_customer_can_log_in(page: Page):
    LoginPage(page).open().login(settings.customer_email, settings.customer_password)
    accountpage = AccountPage(page)
    accountpage.expect_loaded(accountpage.path,accountpage.page_load_element)


@pytest.mark.parametrize("credentials", INVALID_LOGINS)

def test_invalid_login_shows_error(page: Page, credentials: dict):
    login_page = LoginPage(page).open()

    login_page.login(credentials["email"], credentials["password"])

    expect(login_page.login_error).to_be_visible()
    expect(page).to_have_url(re.compile(r"/auth/login"))  # user stays on the login page


def test_empty_form_shows_required_field_errors(page: Page):
    login_page = LoginPage(page).open()

    login_page.submit_button.click()

    expect(login_page.email_error).to_be_visible()
    expect(login_page.password_error).to_be_visible()


def test_saved_session_opens_account_without_logging_in(customer_page: Page):
    """Proves the saved login state works: no login form, straight to the account."""
    accountpage = AccountPage(customer_page).open()
    accountpage.expect_loaded(accountpage.path,accountpage.page_load_element)
