import unittest
import number


class TestNumber(unittest.TestCase):
    def test_square(self):
        self.assertEqual(number.square(3), 9)

        with self.assertRaises(TypeError):
            number.square("3")

    def test_get_sum(self):
        self.assertEqual(number.get_sum(1, 5), 6)

        with self.assertRaises(TypeError):
            number.get_sum("3", 10)

    def test_divide(self):
        division_result = number.divide(11, 3)

        self.assertIsInstance(division_result, number.DivisionResult)

        self.assertEqual(division_result.whole, 3)

        self.assertEqual(division_result.remainder, 2)

        with self.assertRaises(TypeError):
            number.divide("3", 10)

        with self.assertRaises(TypeError):
            number.divide(3.5, 10)

        with self.assertRaises(ZeroDivisionError):
            number.divide(3, 0)


if __name__ == "__main__":
    unittest.main()
