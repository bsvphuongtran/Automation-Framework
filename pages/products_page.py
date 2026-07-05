import allure

from pages.base_page import BasePage


class ProductsPage(BasePage):
    PAGE_TITLE = ".title"
    INVENTORY_ITEM = ".inventory_item"
    INVENTORY_ITEM_NAME = ".inventory_item_name"
    SHOPPING_CART_LINK = ".shopping_cart_link"
    SHOPPING_CART_BADGE = ".shopping_cart_badge"

    @allure.step("Get page title text")
    def get_page_title(self) -> str:
        return self.page.locator(self.PAGE_TITLE).inner_text()

    @allure.step("Get product count")
    def get_product_count(self) -> int:
        return self.page.locator(self.INVENTORY_ITEM).count()

    @allure.step("Click first product title")
    def click_first_product_title(self) -> None:
        self.page.locator(self.INVENTORY_ITEM_NAME).first.click()

    @allure.step("Click Add to cart for first product")
    def click_add_to_cart_first_product(self) -> None:
        self.page.get_by_role("button", name="Add to cart").first.click()

    @allure.step("Get shopping cart badge count")
    def get_cart_badge_count(self) -> int:
        badge = self.page.locator(self.SHOPPING_CART_BADGE)
        if badge.count() == 0:
            return 0
        return int(badge.inner_text())

    @allure.step("Click shopping cart icon")
    def click_cart_icon(self) -> None:
        self.click(self.SHOPPING_CART_LINK)
