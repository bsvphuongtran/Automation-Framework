# 🧠 Automation Skills Guideline (POM + Pytest)


This document provides guidelines for AI and developers on automation coding standards for the Playwright + Pytest project, focusing on **Clean Code** and **Maintainability**.


---


## 🎯 Goals
- **Standardization**: Unify the methodology for writing test cases.
- **Efficiency**: Automate the conversion from Requirements to Scripts.
- **Maintainability**: Ensure easy maintenance during UI changes through the POM structure.


---


## 📁 Project Structure


```text
project-root/
├── pages/             # Page Object Models (POM) - Contains locators and actions
├── helpers/           # Shared test utilities (e.g. Allure decorators)
├── tests/             # Directory for actual test files
│   └── login/
│       ├── test_login_email.py
│       ├── test_login_password.py
│       ├── test_login_button.py
│       ├── test_login_security.py
│       └── test_login_ui_and_redirect.py
├── constants/         # Definitions for text, error messages, and UI constants
├── conftest.py        # Pytest Fixture configurations (Setup/Teardown)
├── pytest.ini         # Pytest execution configuration
└── .env               # Environment variables (URL, Credentials)


my_skill/              # Cursor skill + assets (not part of pytest testpaths)
├── SKILL.md           # This guideline
├── allure.md          # Allure title ordering (zero-padded testcase IDs)
└── assets/
   └── template_testcase.py   # Copy when adding a new ``tests/.../test_*.py`` module
```


When creating a **new test file**, start from `my_skill/assets/template_testcase.py`: copy it under `tests/<area>/`, replace placeholders (`<TestClassName>`, LOGIN ID range, titles, spec text), and follow the inline comments (fixtures, mandatory `[PASSED]` step).


---


## 🧩 Mapping Rules: Testcase ➔ Code


### 1. Testcase Components
Each test function should correspond to a row in the test scenario file (Excel/Google Sheet):

Mapping cột:

| Column | Ý nghĩa | Biến nội bộ |
| --- | --- | --- |
| `＃` | Testcase ID / số thứ tự | `id` |
| `小項目` | Tên testcase | `test_name` |
| `前提条件` | Tiền điều kiện | `prerequisites` |
| `テスト手順` | Các bước test | `steps` |
| `期待する結果` | Kết quả mong đợi | `expected_result` |
| Cột bổ sung nếu có | URL, data, note, API condition | `extra_info` |

Ví dụ:

```text
＃ = Test_003
小項目 = Simple Frame Form
前提条件 = Mở URL
テスト手順 =
  1. Nhập text "Test1" vào textbox có placeholder "Enter your name"
  2. Nhấn vào "Submit" button
期待する結果 =
  Hiển thị text: Success: Hello Test1!
```

Quy tắc parse:

- Mỗi row = 1 testcase độc lập.
- Nếu user chỉ định range/ID, chỉ tạo hoặc sửa đúng testcase trong phạm vi đó.
- Giữ nguyên nội dung tiếng Nhật / tiếng Việt / tiếng Anh trong spec.
- Không tự ý đổi expected text.
- Nếu `期待する結果` có text cụ thể, assert đúng text đó hoặc substring canonical lấy trực tiếp từ spec.
- Nếu tên testcase có ký tự đặc biệt, sanitize thành tên hàm Python hợp lệ nhưng giữ ý nghĩa.
- Nếu trùng tên testcase, thêm suffix rõ nghĩa như `_ok`, `_ng`, `_pass`, `_failed`, `_case1`, `_case2` hoặc suffix theo ID.
- Nếu testcase cố ý fail để tạo screenshot/video/trace evidence, giữ đúng expected fail và báo rõ đây là expected failure theo testcase.

---


### 2. Test Function Format
> [!TIP]
> **Naming Rule**: `test_<feature>_<behavior_to_test>`


| Component | Naming Rule | Example |
| :--- | :--- | :--- |
| **Test File** | `test_<feature>.py` | `test_login_email.py` |
| **Test Class** | `Test<Feature>` | `TestLoginEmail` |
| **Function** | `test_<action>_<expected>` | `test_input_invalid_email_show_error` |


#### Allure: numeric IDs in `@allure.title` (ordering)


Allure may sort by title **as plain text**. For titles such as `テスト配信画面-{id}: …`, **zero-pad `{id}` to 3 digits** (e.g. `052`, `100`) so order matches the spec sequence. See **`my_skill/allure.md`** for the full rule and examples.


---


## 🧱 Page Object Model (POM) Rules


### ❌ WRONG (Writing locators directly in the test)
```python
def test_login(page):
   page.locator("#email").fill("admin@test.com")
   page.click("button[type='submit']")
```


### ✅ CORRECT (Separating UI and Logic)


**In `pages/login_page.py`:**
```python
import allure
from pages.base_page import BasePage


class LoginPage(BasePage):
   EMAIL_INPUT = "#email"
   LOGIN_BUTTON = "button[type='submit']"


   @allure.step("Input email: {email}")
   def input_email(self, email):
       self.fill(self.EMAIL_INPUT, email)


   @allure.step("Click login button")
   def click_login(self):
       self.click(self.LOGIN_BUTTON)
```


**In `tests/login/test_login.py`:**
```python
@allure.title("LOGIN-01: Verify successful login")
def test_valid_login(access_to_login_screen):
   login = access_to_login_screen
   login.input_email("admin@test.com")
   login.click_login()
   # verify logic...
```


---


## 🔎 Locator Discovery Rules


When locator information is uncertain, inspect the real rendered page before finalizing selectors.


1. **Navigate to the exact testcase screen**:
  - If login is required, use existing fixtures, helper flows, or `.env` credentials to authenticate and open the target screen.
  - Do not hardcode credentials in tests, page objects, temporary scripts, or generated documentation.


2. **Prefer stable and maintainable locators**:
  - For new pages or new components, prefer Playwright user-facing locators when they are stable:
    `get_by_role(...)`, `get_by_label(...)`, `get_by_placeholder(...)`, `get_by_text(...)`.
  - For existing POM files, follow the local locator style first to keep consistency.
  - CSS selectors and XPath are acceptable when they are already the project pattern or when user-facing locators are not stable/unique.
  - Avoid brittle XPath/CSS based on dynamic indexes, generated classes, or deeply nested DOM paths.
  - XPath should be reviewed carefully and scoped to stable text/attributes/container context.


3. **Verify uniqueness before adding locators to POM**:
  - Check `locator.count()` and confirm the intended element is selected.
  - Confirm the element is visible/enabled when the testcase needs interaction.
  - Inspect nearby text/attributes when the element is part of a repeated list, table, modal, or form group.


4. **Use scoped DOM output instead of full HTML dumps**:
  - Do not print or save the full page HTML by default.
  - If DOM inspection is needed, capture only the relevant container around the target element.
  - Never commit generated HTML dumps, screenshots, storage states, cookies, tokens, or files containing credentials.


5. **Avoid weak selectors hidden by `.first`**:
  - Use `.first` only when the UI intentionally has repeated elements and the testcase clearly targets the first matching item.
  - If `.first` is needed, document the reason in the POM method name, locator name, or a short comment when it is not obvious.


---


## 🔁 Using Fixtures (Mandatory)


Use **Fixtures** in `conftest.py` to manage page initialization and navigation, keeping test code concise.


- `access_to_login_screen`: Automatically opens the browser to the Login page.
- `access_to_login_screen_with_valid_login_teardown`: Same as above, but after the test the fixture **tear down** runs a successful login with `VALID_EMAIL` / `VALID_PASSWORD` (to reduce lockout after failed-login attempts). In Allure this appears under **fixture tear down**, not inside the test body—prefer this over `try`/`finally` in the test when you need that cleanup.
- `access_to_home_screen`: Automatically logs in and directs the user to the home page.


---


## 🧪 Validation & Constants Handling


- **DO NOT** hardcode error message strings within test code.
- Define them in `constants/messages.py`.


```python
# constants/messages.py
ERROR_REQUIRED_EMAIL = "メールアドレスは必須です"


# test file
assert ERROR_REQUIRED_EMAIL in login.get_error_message()
```


### Assertions and spec wording (strict; no “defensive” `or`)


When the testcase document gives an exact **期待する結果** string—e.g. placeholder text (`例：99`), URL hint (`例：https://example.com`), or error copy—**assert that exact wording** (or the single canonical substring taken verbatim from the spec).


- **Do not** widen assertions with `or` to accept alternate spellings (fullwidth vs halfwidth colon, `http` vs `https`, etc.) to avoid failures.
- If the product UI does not match the spec, the automation should **fail**; the team can confirm with manual QA / the customer and then update either the app or the spec.


Use `or` in assertions only when the **spec itself** documents multiple equally valid outcomes, or for documented alternate flows—not as a silent workaround for uncertainty.


---


## 🧠 Rules for AI Code Generation


1. **Always use POM**: All locators must reside in `pages/` files.
2. **Standard Decorators**:
  - Use `@allure.title("...")` instead of calling functions inside the body.
  - For every testcase, add a description copied from the spec (前提条件 / テスト手順 / 期待する結果) using **`description_md`** (see below)—not raw `@allure.description(...)` in each file.
  - Use `@allure.step("...")` for all action methods in page objects.
3. **Prefer unique locators**: Use the Locator Discovery Rules above before adding selectors. `.first` must not be used to hide weak or ambiguous locators; use it only for intentional repeated elements.
4. **No Duplicate Code**: Create helper methods if an action is repeated.


5. **When Requirements / spec are unclear or incomplete for a testcase**:
  - Example: testcase **通常配信画面-040** depends on behavior from another screen (e.g. お知らせ画面), but the spec does **not** clearly document navigation, preconditions, or expected UI/state.
  - In this situation, still **create the test function and POM hooks** (locators / methods) as far as they can be inferred safely.
  - At the **start of the test body**, immediately mark the test as skipped with a clear reason and testcase ID, instead of guessing behavior:


```python
import pytest


@allure.title("通常配信画面-040: ...")
def test_xxx(...):
   pytest.skip("Spec incomplete for 通常配信画面-040: insufficient information about お知らせ画面 and related flows to implement automation safely")
```


  - The skip reason **must** mention: testcase ID, which part is unclear (e.g. お知らせ画面 transition, missing elements, states), and that information is insufficient to create a reliable testcase.
  - Do **not** silently implement guessed flows; always prefer an explicit `pytest.skip` over speculative automation.


6. **Mandatory testcase ending step (consistency rule)**:
  - Every non-skipped test function (i.e. tests with actual assertions / flows) must end with a block like:


```python
with allure.step("[PASSED] <short summary>"):
   pass
```


  - Keep this consistent with existing tests (e.g. `tests/login/test_login_ui.py`).


7. **`description_md` + Allure description (mandatory)**:
  - **Single definition**: Implement once in `helpers/allure_description.py` and import everywhere:


```python
from helpers import description_md
```


  - **`description_md`** wraps `allure.description(textwrap.dedent(text))` so you can indent multi-line strings in source code for readability; Allure still receives cleanly dedented markdown.
  - Use `@description_md(...)` for **class-level** and **per-test** descriptions (same rules as below).
  - **String layout (inside the triple quotes)**:
  - Open `"""` on a new line after `description_md(`.
  - Content lines may be indented in the **source file** (dedent strips common leading whitespace).
  - For **consistency with the report**, prefer content that reads like the spec (e.g. bullet lines starting at column 0 after dedent).


```python
@description_md(
   """
- **前提条件**: ...
- **テスト手順**: ...
- **期待する結果**: ...
"""
)
```


  - Avoid relying on accidental extra indent **without** `description_md`—that would preserve unwanted spaces in the Allure HTML. If you ever use raw `@allure.description`, keep inner content left-aligned as in the first example above.


8. **Avoid Hardcoded Repeated Characters**:
  - When testing character limits or lengths (e.g., inputting 255 or 4000 characters), avoid using hardcoded repeated strings like `"A" * 4000` or `"ABC"`.
  - Instead, generate random character strings of the required length using POM helper functions (e.g., `self.random_chars(length=...)` or `self.random_data_input_field(length=...)` inherited from `BasePage`). This simulates real-world input better and adheres to clean coding standards.


---


🚀 **Final Goal**: Clean Code - Easy to Maintain - Scalable!


