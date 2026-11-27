# python-totp-generator

Repo đang ở giai đoạn tạo khung. Mục tiêu là tự viết một ứng dụng terminal bằng Python, chỉ dùng thư viện chuẩn, để hiểu cách TOTP tạo mã dùng một lần cho xác thực hai yếu tố (2FA).

Ứng dụng dự kiến nhận khóa Base32 mẫu và Unix timestamp (tính bằng giây) để sinh mã theo RFC 6238. Cấu hình mặc định là 6 chữ số và chu kỳ 30 giây. Chế độ 8 chữ số dùng để đối chiếu dữ liệu mẫu trong Phụ lục B. Giai đoạn học chỉ dùng khóa mẫu. Quét QR, lưu khóa trong kho thông tin xác thực của hệ điều hành và giao diện đồ họa dành cho giai đoạn sau.

## Cấu trúc thư mục

```text
python-totp-generator/
├── README.md
├── .gitignore
├── totp_generator/
│   ├── __init__.py
│   ├── totp.py
│   └── cli.py
└── tests/
    └── test_totp.py
```

## Vai trò của các tệp

- `README.md` ghi mục tiêu và bài tập đầu tiên.
- `.gitignore` bỏ qua môi trường ảo và tệp đệm do Python tạo.
- `totp_generator/__init__.py` đánh dấu thư mục là một gói Python.
- `totp_generator/totp.py` là nơi viết hàm sinh mã TOTP.
- `totp_generator/cli.py` là nơi viết phần nhập khóa mẫu và hiển thị mã trong terminal.
- `tests/test_totp.py` liệt kê các ca kiểm thử sẽ tự viết.

## Bài tập đầu tiên

Trong `totp_generator/totp.py`, tự viết hàm sinh mã TOTP bằng SHA-1 với chu kỳ 30 giây. Hàm nhận khóa Base32 mẫu, Unix timestamp và số chữ số (mặc định 6, có thể chọn 8). Hàm trả về chuỗi có đúng độ dài yêu cầu, giữ cả số `0` ở đầu.

Để tự kiểm tra, dùng khóa `GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ` và timestamp `1111111109`. Kết quả phải là `"07081804"` khi chọn 8 chữ số và `"081804"` khi dùng mặc định 6 chữ số. Mã 8 chữ số lấy từ dòng SHA-1 trong [Phụ lục B của RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html#appendix-B).
