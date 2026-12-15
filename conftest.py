"""Shared pytest fixtures.

Fixture = a reusable setup step that pytest hands to any test that asks for it
by name. pytest-playwright already gives us `page`, `browser`, `new_context`
etc.; the ones below add Toolshop-specific setup.
"""
from pathlib import Path

import pytest
from playwright.sync_api import Playwright, Page

from api.toolshop_api import ToolshopApi
from config.settings import settings
from pages import AccountPage, LoginPage, base_page, HomePage


# ---------- Browser setup ----------
@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright: Playwright):
    """Toolshop uses data-test="..." instead of Playwright's default data-testid."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Every browser context opens relative to the site URL, at a fixed size."""
    return {
        **browser_context_args,
        "base_url": settings.base_url,
        "viewport": {"width": 1440, "height": 900},
    }


@pytest.fixture
def logged_in_page(new_context):
    # 1. Before the test: log in
    context = new_context()
    page = context.new_page()
    LoginPage(page).open().login(settings.customer_email, settings.customer_password)
    AccountPage(page).expect_loaded()

    # 2. The test runs here
    yield page

    # 3. Close the browser
    context.close()



# ---------- API setup ----------
@pytest.fixture(scope="session")
def api_request(playwright: Playwright):
    context = playwright.request.new_context(
        base_url=settings.api_url,
        extra_http_headers={"Accept": "application/json"},
    )
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def api(api_request) -> ToolshopApi:
    return ToolshopApi(api_request)


@pytest.fixture(scope="session")
def customer_token(api: ToolshopApi) -> str:
    """Log in once per run through the API and reuse the token."""
    return api.get_token(settings.customer_email, settings.customer_password)


@pytest.fixture(scope="session")
def buyable_product(api: ToolshopApi) -> dict:
    """Test data comes from the API, so tests never depend on hard-coded product IDs."""
    return api.first_buyable_product()


# ---------- Logged-in browser ----------
@pytest.fixture(scope="session")
def customer_storage_state(browser, browser_context_args, tmp_path_factory) -> Path:
    """Log in through the UI ONCE, save the session (cookies + local storage) to a file.

    Tests that need a logged-in user load this file instead of logging in again,
    which makes the suite faster and keeps login failures in the login tests.
    Each parallel worker gets its own temp folder, so this is safe with pytest-xdist.
    """
    state_file = tmp_path_factory.mktemp("auth") / "customer.json"
    context = browser.new_context(**browser_context_args)
    page = context.new_page()
    LoginPage(page).open().login(settings.customer_email, settings.customer_password)
    account_page = AccountPage(page)
    account_page.expect_loaded(account_page.path,account_page.page_load_element)
    context.storage_state(path=state_file)
    context.close()
    return state_file


@pytest.fixture
def customer_page(new_context, customer_storage_state):
    """A browser page that is already logged in as the demo customer.


    Uses pytest-playwright's `new_context`, so screenshots, video and traces
    on failure still work for these tests.
    """
    context = new_context(storage_state=customer_storage_state)
    return context.new_page()

@pytest.fixture()
def home(page):
     return HomePage(page).open()
