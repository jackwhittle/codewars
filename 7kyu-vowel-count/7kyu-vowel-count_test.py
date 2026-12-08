"""Tests for 7kyu-vowel-count.py.

Run:  python3 -m unittest -v 7kyu-vowel-count_test.py   (from this folder)
"""

import importlib
import random
import string
import unittest

# The module name starts with a digit, so a plain `import` statement can't load it.
get_count = importlib.import_module("7kyu-vowel-count").get_count


class TestGetCount(unittest.TestCase):
    def test_kata_examples(self):
        cases = {"abracadabra": 5}
        for arg, expected in cases.items():
            with self.subTest(arg=arg):
                self.assertEqual(get_count(arg), expected)

    def test_edge_cases(self):
        cases = {
            "": 0,
            " ": 0,
            "rhythm": 0,  # y is not a vowel
            "y": 0,
            "aeiou": 5,
            "a e i o u": 5,
            "bcdfghjklmnpqrstvwxyz": 0,
            "o" * 1000: 1000,
        }
        for arg, expected in cases.items():
            with self.subTest(arg=arg[:20]):
                self.assertEqual(get_count(arg), expected)

    def test_return_type(self):
        self.assertIsInstance(get_count("hello world"), int)
        self.assertIsInstance(get_count(""), int)

    def test_matches_reference(self):
        def reference(s):
            count = 0
            for ch in s:
                if ch in ("a", "e", "i", "o", "u"):
                    count += 1
            return count

        rng = random.Random(0)
        alphabet = string.ascii_lowercase + " "
        for _ in range(500):
            s = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 50)))
            with self.subTest(s=s):
                self.assertEqual(get_count(s), reference(s))


if __name__ == "__main__":
    unittest.main()
