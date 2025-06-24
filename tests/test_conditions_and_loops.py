import unittest
from unittest.mock import patch
import conditions_and_loops


class TestConditionsAndLoops(unittest.TestCase):
    @patch("builtins.print")
    def test_even_or_odd(self, mock):
        conditions_and_loops.even_or_odd(4)
        mock.assert_called_with("Парне")

        conditions_and_loops.even_or_odd(97)
        mock.assert_called_with("Непарне")

        with self.assertRaises(TypeError):
            conditions_and_loops.even_or_odd(3.7)

    def test_filter_even(self):
        self.assertListEqual(
            conditions_and_loops.filter_even([1, 9, 8, 11, 937, 6]), [8, 6]
        )

        self.assertListEqual(conditions_and_loops.filter_even([]), [])

        with self.assertRaises(TypeError):
            conditions_and_loops.filter_even("")


if __name__ == "__main__":
    unittest.main()
