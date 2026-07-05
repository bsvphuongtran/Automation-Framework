import allure
import pytest

from helpers import description_md
from pages.cart_page import CartPage


@description_md(
    """
- **前提条件**: Khi đang hiển thị màn hình Your Cart
- **テスト手順**: Nhấn vào button Remove ở sản phẩm đầu danh sách
- **期待する結果**: Xóa sản phẩm này khỏi danh sách
"""
)
class TestRemoveProductYourCart:
    @allure.title("Test_009: Remove_Product_Your_Cart")
    @pytest.mark.cart
    def test_remove_first_product_from_cart(self, access_to_cart_with_product):
        cart = CartPage(access_to_cart_with_product.page)
        initial_count = cart.get_cart_item_count()
        assert initial_count > 0

        cart.click_remove_first_item()
        assert cart.get_cart_item_count() == initial_count - 1

        with allure.step("[PASSED] Remove button deletes first product from cart list"):
            pass
