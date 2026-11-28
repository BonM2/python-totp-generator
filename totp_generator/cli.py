"""Read a sample Base32 key and display a TOTP code in the terminal."""

import sys
import time

from totp_generator.totp import generate_totp


def main() -> int:
    try:
        secret = input("Enter a sample Base32 key > ").strip()
        timestamp = int(time.time())
        code = generate_totp(secret, timestamp)
    except (EOFError, ValueError):
        print("Please enter a valid sample Base32 key.", file=sys.stderr)
        return 1

    print(code)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
