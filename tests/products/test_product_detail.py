import allure
import pytest

from helpers import description_md
from pages.product_detail_page import ProductDetailPage


@description_md(
    """
- **前提条件**: Mở URL
Khi đang hiển thị màn hình Product
- **テスト手順**: Nhấn vào title sản phẩm
- **期待する結果**: Hiển thị màn hình detail
"""
)
class TestProductDetail:
    @allure.title("Test_006: Product_Detail")
    @pytest.mark.products
    def test_click_product_title_shows_detail_screen(self, access_to_home_screen):
        products = access_to_home_screen
        products.click_first_product_title()
        products.page.wait_for_url("**/inventory-item.html**")

        detail = ProductDetailPage(products.page)
        assert detail.is_displayed()
        assert detail.get_product_name()

        with allure.step("[PASSED] Clicking product title opens detail screen"):
            pass
