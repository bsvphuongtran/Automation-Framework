import allure
import pytest

from constants.messages import CART_PAGE_URL, YOUR_CART_PAGE_TITLE
from helpers import description_md
from pages.cart_page import CartPage


@description_md(
    """
- **前提条件**: Mở URL
Khi đang hiển thị màn hình Product
- **テスト手順**:
  1. Nhấn vào cart icon
- **期待する結果**: Hiển thị màn hình Your Cart
https://www.saucedemo.com/cart.html
Hiển thị các sản phẩm đã add
"""
)
class TestYourCart:
    @allure.title("Test_008: Your_Cart")
    @pytest.mark.cart
    def test_cart_icon_shows_your_cart_with_added_products(self, access_to_home_screen):
        products = access_to_home_screen
        products.click_add_to_cart_first_product()
        products.click_cart_icon()
        products.page.wait_for_url("**/cart.html")

        cart = CartPage(products.page)
        assert cart.page.url == CART_PAGE_URL
        assert cart.get_page_title() == YOUR_CART_PAGE_TITLE
        assert cart.get_cart_item_count() > 0

        with allure.step("[PASSED] Cart icon opens Your Cart with added products"):
            pass
