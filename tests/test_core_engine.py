import unittest
from core_engine import parse_wbfs_header

class TestWii(unittest.TestCase):
    def test_header(self):
        res = parse_wbfs_header(b"WBFS\x00\x01\x00\x00")
        self.assertTrue(res["is_valid_wbfs"])

if __name__ == "__main__":
    unittest.main()
