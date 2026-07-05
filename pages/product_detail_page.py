import allure

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    PRODUCT_NAME = ".inventory_details_name"

    @allure.step("Get product name on detail page")
    def get_product_name(self) -> str:
        return self.page.locator(self.PRODUCT_NAME).inner_text()

    @allure.step("Verify detail page is displayed")
    def is_displayed(self) -> bool:
        return "inventory-item.html" in self.page.url
