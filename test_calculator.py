import unittest
from calculator import calculate


class CalculatorTests(unittest.TestCase):
    def test_operations(self):
        for operator, expected in [('+', 8), ('-', 4), ('*', 12), ('/', 3)]:
            with self.subTest(operator=operator):
                self.assertEqual(calculate(6, 2, operator), expected)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(6, 0, '/')

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(6, 2, '?')


if __name__ == '__main__':
    unittest.main()
