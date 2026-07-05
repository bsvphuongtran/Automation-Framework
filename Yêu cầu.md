Yêu cầu
1. Thiết kế Framework

Áp dụng Page Object Model (POM).
Mỗi màn hình tạo thành một Page Object riêng.
Không viết locator trực tiếp trong test case.
Ví dụ:
pages/
 ├── LoginPage.ts
 ├── ProductPage.ts
 └── CartPage.ts

2. Quản lý Test Data
• Tách dữ liệu test ra file riêng.
• Hỗ trợ đọc dữ liệu từ:
JSON
CSV
Ví dụ:
test-data/
 ├── users.json
 └── users.csvDữ liệu mẫu:
{
  "validUser": {
    "username": "standard_user",
    "password": "secret_sauce"
  }
}

3. Cấu hình Playwright
Trong playwright.config.ts:

Khai báo baseURL
Cấu hình timeout
Chạy song song
Chạy trên nhiều browser
Ví dụ:

Chromium
Firefox
Webkit


4. Tổ chức Test Suite
Phân chia theo chức năng.
Ví dụ:
tests/
 ├── login/
 ├── product/
 ├── cart/
 └── checkout/

5. Viết Automation Test
Ít nhất các testcase sau:
Module Login

Login thành công
Login sai password
Login sai username
Login để trống dữ liệu
Module Product

Hiển thị danh sách sản phẩm
Xem chi tiết sản phẩm
Module Cart

Add product vào cart
Remove product khỏi cart


6. Áp dụng Best Practices
Không phụ thuộc giữa các test
:x: Không được:
TC02 phải chạy sau TC01:white_check_mark: Mỗi testcase tự chuẩn bị dữ liệu.

Smart Wait
:x: Không dùng:
waitForTimeout(5000):white_check_mark: Dùng:
await expect(locator).toBeVisible();hoặc
await page.waitForURL();

Deliverables
Mỗi thành viên cần nộp:
Source code
automation-framework/README
Bao gồm:

Cấu trúc framework
Cách chạy test
Cách thêm test data
Giải thích cách áp dụng POM