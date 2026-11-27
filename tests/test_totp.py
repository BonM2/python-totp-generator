import unittest

from totp_generator.totp import generate_totp


# Dùng cùng khóa Base32 mẫu cho cả ba bài kiểm thử.
SAMPLE_SECRET = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"


class GenerateTotpTests(unittest.TestCase):
    # unittest tự tìm các phương thức có tên bắt đầu bằng test_.
    def test_matches_rfc_6238_sha1_vectors(self):
        # Mỗi cặp gồm timestamp tính bằng giây và mã SHA-1 8 chữ số
        # mong đợi theo Phụ lục B của RFC 6238.
        vectors = (
            (59, "94287082"),
            (1111111109, "07081804"),
            (1111111111, "14050471"),
            (1234567890, "89005924"),
            (2000000000, "69279037"),
            (20000000000, "65353130"),
        )

        # subTest ghi rõ timestamp nếu kết quả sai và vẫn kiểm tra các cặp còn lại.
        for timestamp, expected in vectors:
            with self.subTest(timestamp=timestamp):
                self.assertEqual(generate_totp(SAMPLE_SECRET, timestamp, digits=8), expected)

    def test_changes_at_period_boundary(self):
        # Giây 29 là cuối chu kỳ đầu tiên, giây 30 bắt đầu chu kỳ kế tiếp.
        before_boundary = generate_totp(SAMPLE_SECRET, 29)
        at_boundary = generate_totp(SAMPLE_SECRET, 30)

        # Giây 28 và 29 cùng chu kỳ, nên phải cho cùng mã.
        self.assertEqual(generate_totp(SAMPLE_SECRET, 28), before_boundary)
        # Với khóa mẫu này, mã thay đổi khi bước sang giây 30.
        self.assertNotEqual(before_boundary, at_boundary)
        # Mã của chu kỳ mới giữ nguyên đến hết giây 59.
        self.assertEqual(at_boundary, generate_totp(SAMPLE_SECRET, 59))

    def test_default_code_preserves_leading_zero(self):
        # Bỏ qua digits để kiểm tra mặc định 6 chữ số. So sánh cả chuỗi
        # để phát hiện nếu kết quả bị mất số 0 ở đầu.
        self.assertEqual(generate_totp(SAMPLE_SECRET, 1111111109), "081804")
