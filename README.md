# Automation-Framework

Playwright + Pytest automation for [Sauce Demo](https://www.saucedemo.com/), theo chuẩn POM trong `Request1.md` và checklist `Yêu cầu.md`.

## 1. Cấu trúc framework

```text
Automation-Framework/
├── pages/                  # Page Object Models (locator + action)
│   ├── base_page.py
│   ├── login_page.py
│   ├── products_page.py
│   ├── product_detail_page.py
│   └── cart_page.py
├── test-data/              # Dữ liệu test tách riêng
│   ├── users.json
│   └── users.csv
├── helpers/                # Tiện ích dùng chung
│   ├── allure_description.py
│   └── test_data.py        # Đọc JSON / CSV
├── constants/              # Text UI, error message
├── tests/                  # Test suite theo module
│   ├── login/
│   ├── products/
│   ├── cart/
│   └── checkout/           # Module dự phòng mở rộng
├── conftest.py             # Fixture, timeout, baseURL (Pytest)
├── playwright.config.ts    # baseURL, timeout, parallel, multi-browser
├── pytest.ini              # Cấu hình Pytest
└── .env                    # Override URL / credential (tùy chọn)
```

## 2. Cách chạy test

### Cài đặt (Python — test suite chính)

```bash
pip install -r requirements.txt
python -m playwright install chromium
copy .env.example .env
pytest
```

### Chạy theo module

```bash
pytest tests/login
pytest tests/products
pytest tests/cart
pytest -m login
```

### Chạy song song (parallel)

```bash
pytest -n auto
pytest -n 4 tests/login
```

Cấu hình tương ứng trong `playwright.config.ts`: `fullyParallel: true`, `workers`.

### Chạy đa trình duyệt (multi-browser)

**Pytest + pytest-playwright:**

```bash
pytest --browser chromium
pytest --browser chromium --browser firefox --browser webkit
```

**Playwright Test (TypeScript config):**

```bash
npm install
npx playwright install
npm run test              # chromium + firefox + webkit
npm run test:chromium
npm run test:firefox
npm run test:webkit
```

### Báo cáo Allure

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## 3. Cách thêm test data

### Thêm user trong JSON (`test-data/users.json`)

```json
{
  "validUser": {
    "username": "standard_user",
    "password": "secret_sauce"
  },
  "lockedUser": {
    "username": "locked_out_user",
    "password": "secret_sauce"
  }
}
```

### Thêm user trong CSV (`test-data/users.csv`)

```csv
key,username,password
validUser,standard_user,secret_sauce
lockedUser,locked_out_user,secret_sauce
```

### Đọc trong test / fixture

```python
from helpers.test_data import get_user

valid = get_user("validUser", source="json")
invalid = get_user("invalidUser", source="csv")

username = valid["username"]
password = valid["password"]
```

Hoặc dùng fixture có sẵn:

```python
def test_example(test_users):
    test_users["valid"]["username"]
    test_users["invalid"]["password"]
```

**Override bằng `.env`:** nếu cần credential khác môi trường, set `VALID_USERNAME`, `VALID_PASSWORD`, … trong `.env` (ưu tiên hơn file test-data).

## 4. Giải thích cách áp dụng POM

**Page Object Model (POM)** tách **UI (locator + thao tác)** khỏi **logic test (assert / flow)**.

| Layer | Vai trò | Ví dụ |
| --- | --- | --- |
| `pages/` | Mô tả màn hình, locator, action | `LoginPage.input_username()` |
| `tests/` | Kịch bản test, assert kết quả | Gọi page object, không dùng `#user-name` trực tiếp |
| `test-data/` | Dữ liệu đầu vào | username, password |
| `constants/` | Text mong đợi trên UI | Error message |
| `conftest.py` | Setup/teardown, điều hướng | `access_to_home_screen` |

**Luồng ví dụ — Login thành công:**

```text
Test (tests/login/test_login_success.py)
  → fixture access_to_login_screen
  → LoginPage.input_username / input_password / click_login
  → ProductsPage.get_page_title()
  → assert == PRODUCTS_PAGE_TITLE
```

**Lợi ích:**

- UI đổi selector → sửa một chỗ trong `pages/`, không sửa từng test.
- Test dễ đọc theo nghiệp vụ (login, add cart, remove cart).
- Mỗi test tự chuẩn bị dữ liệu qua fixture, không phụ thuộc thứ tự chạy.
- Chờ thông minh: `wait_for_url`, timeout cấu hình — không dùng `waitForTimeout`.

## 5. Test coverage

| ID | Testcase | File |
| --- | --- | --- |
| Test_001 | Login_failed_1 — để trống username & password | `tests/login/test_login_validation.py` |
| Test_002 | Login_failed_2 — không username, có password | `tests/login/test_login_validation.py` |
| Test_003 | Login_failed_3 — có username, không password | `tests/login/test_login_validation.py` |
| Test_004 | Login_failed_4 — sai username | `tests/login/test_login_validation.py` |
| Test_005 | Login_failed_5 — sai password | `tests/login/test_login_validation.py` |
| Test_006 | Login_success | `tests/login/test_login_success.py` |
| Test_007 | Product_List | `tests/products/test_product_list.py` |
| Test_008 | Product_Detail | `tests/products/test_product_detail.py` |
| Test_009 | Add_cart | `tests/products/test_add_cart.py` |
| Test_010 | Your_Cart | `tests/cart/test_your_cart.py` |
| Test_011 | Remove_Product_Your_Cart | `tests/cart/test_remove_product.py` |

## 6. Cấu hình timeout & baseURL

| Tham số | Mặc định | File |
| --- | --- | --- |
| `URL` | `https://www.saucedemo.com/` | `.env`, `playwright.config.ts`, `conftest.py` |
| Action timeout | 10s | `ACTION_TIMEOUT_MS`, `playwright.config.ts` |
| Navigation timeout | 30s | `NAVIGATION_TIMEOUT_MS`, `playwright.config.ts` |
| Test timeout | 30s | `pytest.ini`, `playwright.config.ts` |
