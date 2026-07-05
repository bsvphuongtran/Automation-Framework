import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.products_page import ProductsPage

load_dotenv()

BASE_URL = os.getenv("URL", "https://www.saucedemo.com/")
VALID_USERNAME = os.getenv("VALID_USERNAME", "standard_user")
VALID_PASSWORD = os.getenv("VALID_PASSWORD", "secret_sauce")
INVALID_USERNAME = os.getenv("INVALID_USERNAME", "wrong_user")
INVALID_PASSWORD = os.getenv("INVALID_PASSWORD", "wrong_password")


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
