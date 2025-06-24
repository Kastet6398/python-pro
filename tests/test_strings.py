import unittest
import strings


class TestStrings(unittest.TestCase):
    def test_string_length(self):
        self.assertEqual(strings.get_string_length("foo"), 3)

    def test_combine_strings(self):
        self.assertEqual(strings.combine_strings("foo", "bar"), "foobar")


if __name__ == "__main__":
    unittest.main()
