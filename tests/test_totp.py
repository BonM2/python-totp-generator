import unittest

from totp_generator.totp import generate_totp


# Use the same sample Base32 key for all three tests.
SAMPLE_SECRET = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"


class GenerateTotpTests(unittest.TestCase):
    # unittest discovers methods whose names start with test_.
    def test_matches_rfc_6238_sha1_vectors(self):
        # Each pair contains a timestamp in seconds and the expected eight-digit
        # HMAC-SHA1 TOTP code from Appendix B of RFC 6238.
        vectors = (
            (59, "94287082"),
            (1111111109, "07081804"),
            (1111111111, "14050471"),
            (1234567890, "89005924"),
            (2000000000, "69279037"),
            (20000000000, "65353130"),
        )

        # Report the timestamp on failure and continue checking the remaining pairs.
        for timestamp, expected in vectors:
            with self.subTest(timestamp=timestamp):
                self.assertEqual(generate_totp(SAMPLE_SECRET, timestamp, digits=8), expected)

    def test_changes_at_period_boundary(self):
        # Second 29 ends the first time step. Second 30 starts the next one.
        before_boundary = generate_totp(SAMPLE_SECRET, 29)
        at_boundary = generate_totp(SAMPLE_SECRET, 30)

        # Seconds 28 and 29 are in the same time step and produce the same code.
        self.assertEqual(generate_totp(SAMPLE_SECRET, 28), before_boundary)
        # With this sample key, the code changes at second 30.
        self.assertNotEqual(before_boundary, at_boundary)
        # The new code stays the same through second 59.
        self.assertEqual(at_boundary, generate_totp(SAMPLE_SECRET, 59))

    def test_default_code_preserves_leading_zero(self):
        # Omit digits to test the six-digit default. Compare the full string
        # to catch a missing leading zero.
        self.assertEqual(generate_totp(SAMPLE_SECRET, 1111111109), "081804")
