import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

from helpers.test_data import get_user
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

load_dotenv()

BASE_URL = os.getenv("URL", "https://www.saucedemo.com/")
ACTION_TIMEOUT_MS = int(os.getenv("ACTION_TIMEOUT_MS", "10000"))
NAVIGATION_TIMEOUT_MS = int(os.getenv("NAVIGATION_TIMEOUT_MS", "30000"))
TEST_TIMEOUT_MS = int(os.getenv("TEST_TIMEOUT_MS", "30000"))

_valid_user = get_user("validUser", source="json")
_invalid_user = get_user("invalidUser", source="csv")


def _env_or_default(key: str, default: str) -> str:
    value = os.getenv(key)
    return value if value else default


VALID_USERNAME = _env_or_default("VALID_USERNAME", _valid_user["username"])
VALID_PASSWORD = _env_or_default("VALID_PASSWORD", _valid_user["password"])
INVALID_USERNAME = _env_or_default("INVALID_USERNAME", _invalid_user["username"])
INVALID_PASSWORD = _env_or_default("INVALID_PASSWORD", _invalid_user["password"])


@pytest.fixture(scope="session")
def browser_type_launch_args():
    headless = os.getenv("HEADLESS", "true").lower() == "true"
    return {"headless": headless}


@pytest.fixture(scope="session")
def browser_context_args():
    return {"base_url": BASE_URL}


@pytest.fixture(autouse=True)
def configure_playwright_timeouts(page: Page):
    page.set_default_timeout(ACTION_TIMEOUT_MS)
    page.set_default_navigation_timeout(NAVIGATION_TIMEOUT_MS)


@pytest.fixture
def test_users():
    return {
        "valid": get_user("validUser", source="json"),
        "invalid": get_user("invalidUser", source="csv"),
    }


@pytest.fixture
def access_to_login_screen(page: Page) -> LoginPage:
    login_page = LoginPage(page)
    login_page.goto(BASE_URL)
    return login_page


@pytest.fixture
def access_to_login_screen_with_valid_login_teardown(
    access_to_login_screen: LoginPage,
) -> LoginPage:
    yield access_to_login_screen
    access_to_login_screen.login(VALID_USERNAME, VALID_PASSWORD)


@pytest.fixture
def access_to_home_screen(page: Page) -> ProductsPage:
    login_page = LoginPage(page)
    login_page.goto(BASE_URL)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    page.wait_for_url("**/inventory.html")
    return ProductsPage(page)


@pytest.fixture
def access_to_cart_with_product(access_to_home_screen: ProductsPage) -> ProductsPage:
    products = access_to_home_screen
    products.click_add_to_cart_first_product()
    products.click_cart_icon()
    products.page.wait_for_url("**/cart.html")
    return products
