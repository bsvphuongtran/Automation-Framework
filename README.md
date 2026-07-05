# Automation-Framework

Playwright + Pytest automation for [Sauce Demo](https://www.saucedemo.com/), following POM guidelines in `Request1.md`.

## Setup

```bash
pip install -r requirements.txt
python -m playwright install chromium
copy .env.example .env
```

Edit `.env` if needed (defaults target Sauce Demo with `standard_user` / `secret_sauce`).

## Run tests

```bash
pytest
pytest --headed
pytest tests/login
allure serve allure-results
```

## Test coverage (Testcase.xlsx)

| ID | Testcase | File |
| --- | --- | --- |
| Test_001 | Login_failed_1 | `tests/login/test_login_validation.py` |
| Test_002 | Login_failed_2 | `tests/login/test_login_validation.py` |
| Test_003 | Login_failed_3 | `tests/login/test_login_validation.py` |
| Test_004 | Login_success | `tests/login/test_login_success.py` |
| Test_005 | Product_List | `tests/products/test_product_list.py` |
| Test_006 | Product_Detail | `tests/products/test_product_detail.py` |
| Test_007 | Add_cart | `tests/products/test_add_cart.py` |
| Test_008 | Your_Cart | `tests/cart/test_your_cart.py` |
| Test_009 | Remove_Product_Your_Cart | `tests/cart/test_remove_product.py` |

## Project structure

```text
pages/          # Page Object Models
helpers/        # Allure description_md helper
constants/      # Error messages and UI constants
tests/          # Test modules grouped by feature
conftest.py     # Fixtures and env config
pytest.ini      # Pytest settings
```
