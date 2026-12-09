"""
Unit test for integer

"""

import unittest
from integer_list import integer_find


class IntegerListTestCase(unittest.TestCase):
    def test_integer_find(self):
        number = 23
        self.assertFalse(integer_find(number))
        number = 1936
        self.assertTrue(integer_find(number))
        number = 7777
        self.assertFalse(integer_find(number))

    def test_supplied_sequence(self):
        integers = [3, -1, 3, 2, 3]
        self.assertTrue(integer_find(-1, integers))
        self.assertFalse(integer_find(3, integers))
        self.assertFalse(integer_find(3, []))
        self.assertEqual([3, -1, 3, 2, 3], integers)


if __name__ == "__main__":
    unittest.main()
