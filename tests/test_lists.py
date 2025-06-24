import unittest
import lists


class TestLists(unittest.TestCase):
    def test_calculate_average(self):
        self.assertEqual(lists.calculate_average([3, 9, 8, 5]), 6.25)

        with self.assertRaises(TypeError):
            lists.calculate_average("")

        with self.assertRaises(ValueError):
            lists.calculate_average([])

    def test_common_items(self):
        self.assertEqual(
            lists.common_items(
                ["iii", 1, 9, {1: 2}, [], None, 7, [5], "12"],
                [None, "qwe", 4, [12], 7, [], 2, 8, 7, "12", {1: 2}],
            ),
            [{1: 2}, [], None, 7, "12"],
        )

        self.assertEqual(lists.common_items([1, "2"], [None, [], 3]), [])

        with self.assertRaises(TypeError):
            lists.common_items("", [])


if __name__ == "__main__":
    unittest.main()
