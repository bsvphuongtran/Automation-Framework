import allure
import pytest

from constants.messages import (
    ERROR_USERNAME_PASSWORD_MISMATCH,
    ERROR_USERNAME_REQUIRED,
)
from conftest import INVALID_PASSWORD, INVALID_USERNAME, VALID_USERNAME
from helpers import description_md


@description_md(
    """
- **前提条件**: Mở URL
- **テスト手順**:
  1. Không nhập username
  2. Không nhập password
  3. Nhấn vào buttonLogin
- **期待する結果**: Hiển thị thông báo "Epic sadface: Username is required"
"""
)
class TestLoginValidation:
    @allure.title("Test_001: Login_failed_1")
    @pytest.mark.login
    def test_empty_username_password_shows_required_error(
        self, access_to_login_screen_with_valid_login_teardown
    ):
        login = access_to_login_screen_with_valid_login_teardown
        login.click_login()
        assert login.get_error_message() == ERROR_USERNAME_REQUIRED

        with allure.step("[PASSED] Empty login shows username required error"):
            pass

    @allure.title("Test_002: Login_failed_2")
    @pytest.mark.login
    def test_invalid_username_shows_mismatch_error(
        self, access_to_login_screen_with_valid_login_teardown
    ):
        login = access_to_login_screen_with_valid_login_teardown
        login.input_username(INVALID_USERNAME)
        login.input_password(INVALID_PASSWORD)
        login.click_login()
        assert login.get_error_message() == ERROR_USERNAME_PASSWORD_MISMATCH

        with allure.step("[PASSED] Invalid username shows credential mismatch error"):
            pass

    @allure.title("Test_003: Login_failed_3")
    @pytest.mark.login
    def test_invalid_password_shows_mismatch_error(
        self, access_to_login_screen_with_valid_login_teardown
    ):
        login = access_to_login_screen_with_valid_login_teardown
        login.input_username(VALID_USERNAME)
        login.input_password(INVALID_PASSWORD)
        login.click_login()
        assert login.get_error_message() == ERROR_USERNAME_PASSWORD_MISMATCH

        with allure.step("[PASSED] Invalid password shows credential mismatch error"):
            pass
