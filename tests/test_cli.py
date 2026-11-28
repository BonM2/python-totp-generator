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
            # Use an RFC test timestamp to make the expected code reproducible.
            with patch("totp_generator.cli.time.time", return_value=1111111109):
                exit_code = main()

        self.assertEqual(exit_code, 0)
        self.assertEqual(output.getvalue().strip(), "081804")

    def test_reports_invalid_base32_key(self):
        errors = StringIO()
        # An exclamation mark makes the input invalid Base32.
        with patch("builtins.input", return_value="INVALID!"), redirect_stderr(errors):
            exit_code = main()

        self.assertEqual(exit_code, 1)
        self.assertIn("valid sample Base32 key", errors.getvalue())

    def test_reports_empty_key(self):
        errors = StringIO()
        # Pressing Enter at the prompt submits an empty string.
        with patch("builtins.input", return_value=""), redirect_stderr(errors):
            exit_code = main()

        self.assertEqual(exit_code, 1)
        self.assertIn("valid sample Base32 key", errors.getvalue())
