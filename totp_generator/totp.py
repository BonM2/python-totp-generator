"""Sinh mã TOTP từ khóa mẫu và thời điểm theo RFC 6238."""

from base64 import b32decode
from hmac import digest


def generate_totp(secret: str, timestamp: int, digits: int = 6, period: int = 30) -> str:
    """Return the SHA-1 TOTP code for a Base32 secret and Unix time in seconds."""

    # Kiểm tra số chữ số, độ dài mỗi khoảng thời gian và dữ liệu đầu vào.
    if digits not in (6, 8):
        raise ValueError("digits must be 6 or 8")
    if period <= 0:
        raise ValueError("period must be positive")
    if timestamp < 0:
        raise ValueError("timestamp must be non-negative")
    if not secret:
        raise ValueError("secret must not be empty")

    # Thêm dấu "=" nếu cần để độ dài chuỗi là bội số của 8.
    # Giải mã khóa Base32 thành bytes. casefold=True cho phép nhập chữ thường.
    key = b32decode(secret + "=" * (-len(secret) % 8), casefold=True)

    # Tính số thứ tự của khoảng thời gian hiện tại.
    # Ví dụ, với period = 30, các giây từ 60 đến 89 đều cho time_step = 2.
    time_step = timestamp // period

    # Biểu diễn bộ đếm bằng đúng 8 byte, với byte có trọng số cao ở bên trái.
    counter = time_step.to_bytes(8, "big") # 00 00 00 00 00 00 00 00
    
    # Tính HMAC-SHA1 từ khóa bí mật và bộ đếm. Kết quả dài 20 byte.
    mac = digest(key, counter, "sha1")

    # Lấy 4 bit thấp của byte cuối để xác định vị trí bắt đầu, từ 0 đến 15.
    # Ví dụ, nếu byte cuối là 0xAB thì offset là 0x0B, tức 11.
    offset = mac[-1] & 0x0F

    # Đọc 4 byte liên tiếp từ offset thành số nguyên.
    # Mặt nạ 0x7FFFFFFF đặt bit cao nhất về 0, giữ lại 31 bit thấp.
    value = int.from_bytes(mac[offset:offset + 4], "big") & 0x7FFFFFFF

    # Lấy digits chữ số cuối rồi thêm số 0 ở đầu nếu thiếu.
    # Ví dụ, với digits = 6, kết quả 12345 sẽ thành "012345".
    return str(value % 10 ** digits).zfill(digits)