"""Nhập khóa Base32 mẫu và hiển thị mã TOTP trong terminal."""

import sys
import time

from totp_generator.totp import generate_totp


def main() -> int:
    try:
        secret = input("Nhập khóa Base32 mẫu > ").strip()
        timestamp = int(time.time())
        code = generate_totp(secret, timestamp)
    except (EOFError, ValueError):
        print("Vui lòng nhập khóa Base32 mẫu hợp lệ.", file=sys.stderr)
        return 1

    print(code)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
