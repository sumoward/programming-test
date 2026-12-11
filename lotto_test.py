import datetime
import unittest
from unittest.mock import patch

from lotto import DUBLIN, lotto_day


class LottoTestCase(unittest.TestCase):
    def test_default_reads_clock_at_each_call(self):
        with patch('lotto.datetime', wraps=datetime.datetime) as clock:
            clock.now.side_effect = [
                datetime.datetime(2025, 1, 1, 19, 59, tzinfo=DUBLIN),
                datetime.datetime(2025, 1, 1, 20, 0, tzinfo=DUBLIN),
            ]
            self.assertEqual(datetime.date(2025, 1, 1), lotto_day())
            self.assertEqual(datetime.date(2025, 1, 4), lotto_day())
            self.assertEqual(2, clock.now.call_count)

    def test_date_without_time(self):
        self.assertEqual(datetime.date(2014, 7, 19),
                         lotto_day('2014-07-18'))
        self.assertEqual(datetime.date(2014, 12, 31),
                         lotto_day('2014-12-31'))
        self.assertEqual(datetime.date(2015, 1, 3),
                         lotto_day(datetime.date(2015, 1, 1)))

    def test_draw_time_and_dublin_conversion(self):
        self.assertEqual(datetime.date(2025, 7, 5),
                         lotto_day(datetime.datetime(2025, 7, 5, 19, 59)))
        self.assertEqual(datetime.date(2025, 7, 9),
                         lotto_day(datetime.datetime(2025, 7, 5, 20, 1)))
        cutoff = datetime.datetime(2025, 7, 5, 19, tzinfo=datetime.timezone.utc)
        self.assertEqual(datetime.date(2025, 7, 9), lotto_day(cutoff))


if __name__ == "__main__":
    unittest.main()