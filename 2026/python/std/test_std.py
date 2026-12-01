import unittest

from std import top_n


class TestStd(unittest.TestCase):
    def test_top_n(self):
        data = [(1, 20), (2, 50), (3, 10), (4, 100)]
        self.assertEqual([k for k, _ in top_n(data, 2)], [4, 2])


if __name__ == "__main__":
    unittest.main()
