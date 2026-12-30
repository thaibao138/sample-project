import unittest

from main import calculate


class CalculateTest(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(calculate(2, "+", 3), 5)
        self.assertEqual(calculate(2, "-", 3), -1)
        self.assertEqual(calculate(6, "x", 7), 42)
        self.assertEqual(calculate(9, "/", 2), 4.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(1, "/", 0)

    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculate(1, "%", 2)


if __name__ == "__main__":
    unittest.main()
