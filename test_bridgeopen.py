import unittest
import tempfile
import hashlib
from pathlib import Path

from bridgeopen import (
    file_hash,
    verify_file,
    password_strength,
    file_info
)


class TestBridgeopen(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "sample.txt"
        self.path.write_bytes(b"Hello Bridgeopen")

    def test_file_hash(self):
        expected = hashlib.sha256(
            b"Hello Bridgeopen"
        ).hexdigest()
        self.assertEqual(file_hash(self.path), expected)

    def test_verify_file(self):
        self.assertTrue(
            verify_file(self.path, file_hash(self.path))
        )

    def test_invalid_hash(self):
        self.assertFalse(
            verify_file(self.path, "0" * 64)
        )

    def test_weak_password(self):
        self.assertEqual(password_strength("abc"), "Weak")

    def test_password_complexity(self):
        self.assertEqual(
            password_strength("Example!12345678"),
            "Strong by basic checks"
        )

    def test_file_info(self):
        info = file_info(self.path)
        self.assertEqual(info["Name"], "sample.txt")
        self.assertEqual(info["Extension"], ".txt")
        self.assertEqual(info["Size"], 16)


if __name__ == "__main__":
    unittest.main()
