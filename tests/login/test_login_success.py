import allure
import pytest

from constants.messages import PRODUCTS_PAGE_TITLE, PRODUCTS_PAGE_URL
from conftest import VALID_PASSWORD, VALID_USERNAME
from helpers import description_md
from pages.products_page import ProductsPage


@description_md(
    """
- **前提条件**: Mở URL
- **テスト手順**:
  1. Nhập đúng username: standard_user
  2. Nhập đúng password: secret_sauce
  3. Nhấn vào buttonLogin
- **期待する結果**: Login thành công. Hiển thị màn hình Products
https://www.saucedemo.com/inventory.html
"""
)
class TestLoginSuccess:
    @allure.title("Test_006: Login_success")
    @pytest.mark.login
    def test_valid_credentials_show_products_screen(self, access_to_login_screen):
        login = access_to_login_screen
        login.login(VALID_USERNAME, VALID_PASSWORD)
        login.page.wait_for_url("**/inventory.html")

        assert login.page.url == PRODUCTS_PAGE_URL

        products = ProductsPage(login.page)
        assert products.get_page_title() == PRODUCTS_PAGE_TITLE

        with allure.step("[PASSED] Valid login navigates to Products screen"):
            pass
