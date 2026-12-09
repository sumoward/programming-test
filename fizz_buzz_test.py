"""
Unit test for fizz buzz

"""

import io
import unittest
from contextlib import redirect_stdout

from fizzbuzz import fizzbuzz, loop


class FizzBuzzTestCase(unittest.TestCase):
    def test_rules(self):
        for number, expected in [(1, '1'), (3, 'Fizz'), (5, 'Buzz'), (15, 'FizzBuzz')]:
            with self.subTest(number=number):
                self.assertEqual(expected, fizzbuzz(number))

    def test_loop_includes_both_endpoints(self):
        output = io.StringIO()
        with redirect_stdout(output):
            loop()
        lines = output.getvalue().splitlines()
        self.assertEqual(100, len(lines))
        self.assertEqual('1', lines[0])
        self.assertEqual('Buzz', lines[-1])


if __name__ == "__main__":
    unittest.main()
