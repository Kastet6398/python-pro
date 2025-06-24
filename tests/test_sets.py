import unittest
import sets


class TestSets(unittest.TestCase):
    def test_add_sets(self):
        self.assertSetEqual(
            sets.add_sets(
                {1, "2", 3j + 4, None},
                {None, 4, "abc", 2222},
            ),
            {1, "2", 3j + 4, None, 4, "abc", 2222},
        )

        with self.assertRaises(TypeError):
            sets.add_sets([], {})

    def test_is_subset(self):
        self.assertTrue(sets.is_subset({1, 5}, {0, 1, 2, 3, 4, 5, 6, 7}))
        self.assertFalse(sets.is_subset({1, 5, 8}, {0, 1, 2, 3, 4, 5, 6, 7}))

        with self.assertRaises(TypeError):
            sets.is_subset([], {})


if __name__ == "__main__":
    unittest.main()
