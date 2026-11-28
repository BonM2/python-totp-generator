import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest.mock import patch

from totp_generator.cli import main


SAMPLE_SECRET = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"


class CliTests(unittest.TestCase):
    def test_prints_code_for_sample_key(self):
        output = StringIO()
        with patch("builtins.input", return_value=SAMPLE_SECRET), redirect_stdout(output):
            # Dùng timestamp trong bộ dữ liệu RFC để kết quả luôn kiểm chứng được.
            with patch("totp_generator.cli.time.time", return_value=1111111109):
                exit_code = main()

        self.assertEqual(exit_code, 0)
        self.assertEqual(output.getvalue().strip(), "081804")

    def test_reports_invalid_base32_key(self):
        errors = StringIO()
        # Dấu ! không thuộc bảng ký tự Base32.
        with patch("builtins.input", return_value="INVALID!"), redirect_stderr(errors):
            exit_code = main()

        self.assertEqual(exit_code, 1)
        self.assertIn("khóa Base32 mẫu hợp lệ", errors.getvalue())

    def test_reports_empty_key(self):
        errors = StringIO()
        # Nhấn Enter ngay ở lời nhắc sẽ gửi một chuỗi rỗng.
        with patch("builtins.input", return_value=""), redirect_stderr(errors):
            exit_code = main()

        self.assertEqual(exit_code, 1)
        self.assertIn("khóa Base32 mẫu hợp lệ", errors.getvalue())
