# Python TOTP Generator

## Overview

Python TOTP Generator uses a Base32-encoded shared secret and the current time to generate a time-based one-time password (TOTP). It provides a command-line tool and a Tkinter desktop app. The project implements the HMAC-SHA1 variant of RFC 6238 to show how authenticator apps generate codes for two-factor authentication (2FA). [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html)

## Features

- The CLI prints one six-digit code for the current 30-second time step.
- The Mini 2FA desktop app generates a six-digit code on demand and clears the previous code when the key is invalid.
- `generate_totp()` accepts an explicit Unix timestamp, supports six or eight digits and custom time steps, and preserves leading zeros.
- The generator accepts lowercase Base32 and fills in missing padding. The CLI reports empty or malformed keys.

QR scanning and operating-system key storage are possible future extensions.

## Getting Started

Use Python 3.7 or later. The project uses only the standard library, including `hmac.digest()`, which was introduced in Python 3.7. [Python `hmac` documentation](https://docs.python.org/3/library/hmac.html#hmac.digest)

Open PowerShell in the repository root and run the CLI.

```powershell
python -m totp_generator.cli
```

When prompted, paste the public test key shown in the example below. The CLI prints a code for the current time and exits.

### Launch Mini 2FA

Run `python -m tkinter` to check that Tkinter can open a window. Close the demo window, then start the app from the repository root.

```powershell
python -m totp_generator.gui.app
```

Paste the public test key into the Base32 key field and select **Tạo mã** to generate a code for the current time.

### Run the Tests

The tests cover the RFC 6238 SHA-1 vectors, time-step boundaries, leading zeros, and CLI input handling.

```powershell
python -m unittest discover -s tests -v
```

## Example

To reproduce a known result, call `generate_totp()` with the public RFC test key and Unix timestamp `59`. The example uses the default 30-second time step. [RFC 6238, Appendix B](https://www.rfc-editor.org/rfc/rfc6238.html#appendix-B)

```powershell
@'
from totp_generator.totp import generate_totp

secret = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
print(generate_totp(secret, timestamp=59, digits=8))
print(generate_totp(secret, timestamp=59))
'@ | python -
```

The first line is the RFC's eight-digit result. The second line uses the generator's default six-digit setting.

```text
94287082
287082
```

## How It Works

1. **Decode the secret.** Base32 represents the shared secret as text. Decoding it recovers the bytes used as the HMAC key.
2. **Compute the time counter.** Divide Unix time in seconds by the time-step length and keep the integer quotient. Encode the counter as eight big-endian bytes.
3. **Compute HMAC-SHA1.** Use the decoded secret as the key and the counter bytes as the message.
4. **Format the TOTP.** Extract a 31-bit integer from the digest using dynamic truncation. Take the last six or eight decimal digits and pad with leading zeros as needed.

An authenticator and a verifier can compute the same code independently when they use the same secret, time counter, and code length.

The algorithm lives in `totp_generator/totp.py`. The terminal interface lives in `totp_generator/cli.py`, and the desktop interface lives in `totp_generator/gui/app.py`. The `tests/` directory covers the algorithm and CLI.
