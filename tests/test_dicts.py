import unittest
import dicts


class TestDicts(unittest.TestCase):
    def test_get_dict_keys(self):
        self.assertEqual(dicts.get_dict_keys({1: 2, None: 4}), [1, None])

        with self.assertRaises(TypeError):
            dicts.get_dict_keys([])

    def test_add_dicts(self):
        self.assertDictEqual(
            dicts.add_dicts(
                {
                    1: "2",
                    None: 4,
                    1j + 3: 6,
                    "7": {},
                },
                {
                    2: 3,
                    4: {5: 5},
                    6: "7",
                    1j + 3: 10,
                },
            ),
            {1: "2", None: 4, 2: 3, 4: {5: 5}, "7": {}, 6: "7", 1j + 3: 10},
        )

        with self.assertRaises(TypeError):
            dicts.add_dicts([], {})


if __name__ == "__main__":
    unittest.main()
