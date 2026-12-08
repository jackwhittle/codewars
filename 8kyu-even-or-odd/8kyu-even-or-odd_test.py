"""Tests for 8kyu-even-or-odd.py.

Run:  python3 -m unittest -v 8kyu-even-or-odd_test.py   (from this folder)
"""

import importlib
import unittest

# The module name starts with a digit, so a plain `import` statement can't load it.
even_or_odd = importlib.import_module("8kyu-even-or-odd").even_or_odd


class TestEvenOrOdd(unittest.TestCase):
    def test_kata_examples(self):
        cases = {2: "Even", 1: "Odd", 0: "Even", 7: "Odd", -1: "Odd"}
        for number, expected in cases.items():
            with self.subTest(number=number):
                self.assertEqual(even_or_odd(number), expected)

    def test_negative_numbers(self):
        for number, expected in ((-2, "Even"), (-3, "Odd"), (-100, "Even")):
            with self.subTest(number=number):
                self.assertEqual(even_or_odd(number), expected)

    def test_large_numbers(self):
        self.assertEqual(even_or_odd(2**63), "Even")
        self.assertEqual(even_or_odd(2**63 + 1), "Odd")

    def test_returns_str(self):
        self.assertIsInstance(even_or_odd(4), str)
        self.assertIsInstance(even_or_odd(5), str)

    def test_matches_brute_force_definition(self):
        def reference(n):
            # Even means some integer k exists with 2k == n.
            return "Even" if any(2 * k == n for k in range(-abs(n), abs(n) + 1)) else "Odd"

        for number in range(-200, 201):
            with self.subTest(number=number):
                self.assertEqual(even_or_odd(number), reference(number))


if __name__ == "__main__":
    unittest.main()
