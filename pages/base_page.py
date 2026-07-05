import random
import string

import allure
from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @allure.step("Navigate to: {url}")
    def goto(self, url: str) -> None:
        self.page.goto(url)

    @allure.step("Fill field: {selector}")
    def fill(self, selector: str, value: str) -> None:
        self.page.locator(selector).fill(value)

    @allure.step("Click: {selector}")
    def click(self, selector: str) -> None:
        self.page.locator(selector).click()

    def random_chars(self, length: int) -> str:
        return "".join(random.choices(string.ascii_letters + string.digits, k=length))
