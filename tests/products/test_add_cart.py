import allure
import pytest

from helpers import description_md


@description_md(
    """
- **前提条件**: Mở URL
Khi đang hiển thị màn hình Product
- **テスト手順**: Nhấn vào button "Add to cart"
- **期待する結果**: Add product vào cart
("shopping_cart_link" sẽ được +1)
"""
)
class TestAddCart:
    @allure.title("Test_007: Add_cart")
    @pytest.mark.products
    def test_add_to_cart_increments_cart_badge(self, access_to_home_screen):
        products = access_to_home_screen
        initial_count = products.get_cart_badge_count()
        products.click_add_to_cart_first_product()
        assert products.get_cart_badge_count() == initial_count + 1

        with allure.step("[PASSED] Add to cart increments shopping cart badge by 1"):
            pass
