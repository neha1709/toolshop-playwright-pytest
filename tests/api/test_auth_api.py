import pytest

from api.toolshop_api import ToolshopApi
from config.settings import settings
from test_data import INVALID_LOGINS

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_login_returns_access_token(api: ToolshopApi):
    response = api.login(settings.customer_email, settings.customer_password)

    assert response.status == 200
    assert response.json().get("access_token"), "access_token missing or empty"


@pytest.mark.parametrize("credentials", INVALID_LOGINS)
def test_login_with_bad_credentials_is_rejected(api: ToolshopApi, credentials: dict):
    response = api.login(credentials["email"], credentials["password"])

    assert response.status == 401
    assert "access_token" not in response.json()


def test_me_returns_logged_in_customer(api: ToolshopApi, customer_token: str):
    response = api.get_me(customer_token)

    assert response.status == 200
    assert response.json()["email"] == settings.customer_email


def test_me_without_token_is_unauthorized(api: ToolshopApi):
    assert api.get_me(token=None).status == 401


def test_invoices_need_a_token(api: ToolshopApi, customer_token: str):
    assert api.get_invoices(token=None).status == 401
    assert api.get_invoices(customer_token).status == 200
