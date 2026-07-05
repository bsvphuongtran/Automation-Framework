import allure

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    @allure.step("Input username: {username}")
    def input_username(self, username: str) -> None:
        self.fill(self.USERNAME_INPUT, username)

    @allure.step("Input password")
    def input_password(self, password: str) -> None:
        self.fill(self.PASSWORD_INPUT, password)

    @allure.step("Click login button")
    def click_login(self) -> None:
        self.click(self.LOGIN_BUTTON)

    @allure.step("Get error message")
    def get_error_message(self) -> str:
        return self.page.locator(self.ERROR_MESSAGE).inner_text()

    @allure.step("Login with username and password")
    def login(self, username: str, password: str) -> None:
        self.input_username(username)
        self.input_password(password)
        self.click_login()
