"""Generate TOTP codes from a sample key and timestamp using RFC 6238."""

from base64 import b32decode
from hmac import digest


def generate_totp(secret: str, timestamp: int, digits: int = 6, period: int = 30) -> str:
    """Return the SHA-1 TOTP code for a Base32 secret and Unix time in seconds."""

    # Validate the code length, time step, timestamp, and secret.
    if digits not in (6, 8):
        raise ValueError("digits must be 6 or 8")
    if period <= 0:
        raise ValueError("period must be positive")
    if timestamp < 0:
        raise ValueError("timestamp must be non-negative")
    if not secret:
        raise ValueError("secret must not be empty")

    # Add "=" padding until the length is a multiple of eight.
    # Decode the Base32 secret to bytes. casefold=True accepts lowercase letters.
    key = b32decode(secret + "=" * (-len(secret) % 8), casefold=True)

    # Compute the index of the current time step.
    # With period = 30, timestamps from 60 through 89 all give time_step = 2.
    time_step = timestamp // period

    # Encode the counter as eight bytes, with the most significant byte first.
    counter = time_step.to_bytes(8, "big")

    # Compute the 20-byte HMAC-SHA1 digest using the secret and counter.
    mac = digest(key, counter, "sha1")

    # Use the last byte's four low bits to select an offset from 0 through 15.
    # For example, a last byte of 0xAB gives an offset of 0x0B, or 11.
    offset = mac[-1] & 0x0F

    # Read four bytes starting at the offset as a big-endian integer.
    # The mask 0x7FFFFFFF clears the highest bit and keeps the lowest 31 bits.
    value = int.from_bytes(mac[offset:offset + 4], "big") & 0x7FFFFFFF

    # Keep the requested number of trailing digits and pad with leading zeros.
    # For example, with digits = 6, 12345 becomes "012345".
    return str(value % 10 ** digits).zfill(digits)
