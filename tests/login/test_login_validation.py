import allure
import pytest

from constants.messages import (
    ERROR_PASSWORD_REQUIRED,
    ERROR_USERNAME_PASSWORD_MISMATCH,
    ERROR_USERNAME_REQUIRED,
)
from conftest import INVALID_PASSWORD, INVALID_USERNAME, VALID_PASSWORD, VALID_USERNAME
from helpers import description_md


class TestLoginValidation:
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
    @allure.title("Test_001: Login_failed_1")
    @pytest.mark.login
    def test_empty_username_password_shows_username_required_error(
        self, access_to_login_screen_with_valid_login_teardown
    ):
        login = access_to_login_screen_with_valid_login_teardown
        login.click_login()
        assert login.get_error_message() == ERROR_USERNAME_REQUIRED

        with allure.step("[PASSED] Empty username and password show username required error"):
            pass

    @description_md(
        """
- **前提条件**: Mở URL
- **テスト手順**:
  1. Không nhập username
  2. Nhập password
  3. Nhấn vào buttonLogin
- **期待する結果**: Hiển thị thông báo "Epic sadface: Username is required"
"""
    )
    @allure.title("Test_002: Login_failed_2")
    @pytest.mark.login
    def test_empty_username_with_password_shows_username_required_error(
        self, access_to_login_screen_with_valid_login_teardown
    ):
        login = access_to_login_screen_with_valid_login_teardown
        login.input_password(VALID_PASSWORD)
        login.click_login()
        assert login.get_error_message() == ERROR_USERNAME_REQUIRED

        with allure.step("[PASSED] Password only shows username required error"):
            pass

    @description_md(
        """
- **前提条件**: Mở URL
- **テスト手順**:
  1. Nhập username
  2. Không nhập password
  3. Nhấn vào buttonLogin
- **期待する結果**: Hiển thị thông báo "Epic sadface: Password is required"
"""
    )
    @allure.title("Test_003: Login_failed_3")
    @pytest.mark.login
    def test_username_without_password_shows_password_required_error(
        self, access_to_login_screen_with_valid_login_teardown
    ):
        login = access_to_login_screen_with_valid_login_teardown
        login.input_username(VALID_USERNAME)
        login.click_login()
        assert login.get_error_message() == ERROR_PASSWORD_REQUIRED

        with allure.step("[PASSED] Username only shows password required error"):
            pass

    @description_md(
        """
- **前提条件**: Mở URL
- **テスト手順**:
  1. Nhập sai username
  2. Nhập password
  3. Nhấn vào buttonLogin
- **期待する結果**: Hiển thị thông báo "Epic sadface: Username and password do not match any user in this service"
"""
    )
    @allure.title("Test_004: Login_failed_4")
    @pytest.mark.login
    def test_invalid_username_shows_mismatch_error(
        self, access_to_login_screen_with_valid_login_teardown
    ):
        login = access_to_login_screen_with_valid_login_teardown
        login.input_username(INVALID_USERNAME)
        login.input_password(VALID_PASSWORD)
        login.click_login()
        assert login.get_error_message() == ERROR_USERNAME_PASSWORD_MISMATCH

        with allure.step("[PASSED] Invalid username shows credential mismatch error"):
            pass

    @description_md(
        """
- **前提条件**: Mở URL
- **テスト手順**:
  1. Nhập đúng username
  2. Nhập sai password
  3. Nhấn vào buttonLogin
- **期待する結果**: Hiển thị thông báo "Epic sadface: Username and password do not match any user in this service"
"""
    )
    @allure.title("Test_005: Login_failed_5")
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
