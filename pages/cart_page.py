import allure

from pages.base_page import BasePage


class CartPage(BasePage):
    PAGE_TITLE = ".title"
    CART_ITEM = ".cart_item"

    @allure.step("Get page title text")
    def get_page_title(self) -> str:
        return self.page.locator(self.PAGE_TITLE).inner_text()

    @allure.step("Get cart item count")
    def get_cart_item_count(self) -> int:
        return self.page.locator(self.CART_ITEM).count()

    @allure.step("Click Remove for first cart item")
    def click_remove_first_item(self) -> None:
        self.page.get_by_role("button", name="Remove").first.click()
