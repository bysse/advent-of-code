import unittest

from std import read
from main import part1, part2

# Set to the example answers; 0 skips the test.
WANT1, WANT2 = "dceacbed", "edebcaac"


class TestMain(unittest.TestCase):
    def test_part1(self):
        if WANT1 == 0:
            self.skipTest("WANT1 not set")
        self.assertEqual(part1(read("test.txt")), WANT1)

    def test_part2(self):
        if WANT2 == 0:
            self.skipTest("WANT2 not set")
        self.assertEqual(part2(read("test.txt")), WANT2)


if __name__ == "__main__":
    unittest.main()
