import allure
import pytest

from helpers import description_md


@description_md(
    """
- **前提条件**: Mở URL
Khi đang hiển thị màn hình Product
- **テスト手順**: Kiểm tra danh sách sản phẩm
- **期待する結果**: Hiển thị danh sách sản phẩm
"""
)
class TestProductList:
    @allure.title("Test_007: Product_List")
    @pytest.mark.products
    def test_product_list_is_displayed(self, access_to_home_screen):
        products = access_to_home_screen
        assert products.get_product_count() > 0

        with allure.step("[PASSED] Product list is displayed on Products screen"):
            pass
