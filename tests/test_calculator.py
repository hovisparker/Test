import unittest

from calc.calculator import calculate


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate("add", 2, 3), 5)

    def test_sub(self):
        self.assertEqual(calculate("sub", 9, 4), 5)

    def test_mul(self):
        self.assertEqual(calculate("mul", 3, 4), 12)

    def test_div(self):
        self.assertEqual(calculate("div", 8, 2), 4)

    def test_div_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("div", 8, 0)

    def test_invalid_op(self):
        with self.assertRaises(ValueError):
            calculate("pow", 2, 3)


if __name__ == "__main__":
    unittest.main()
