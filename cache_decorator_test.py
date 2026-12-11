import unittest

from cache_decorator import fib1, fib2, lru


class CacheDecoratorTestCase(unittest.TestCase):
    def test_hit_refreshes_recency_and_least_recent_key_is_evicted(self):
        calls = []

        @lru(maxsize=2)
        def double(value):
            calls.append(value)
            return value * 2

        self.assertEqual([2, 4, 2, 6, 2, 4],
                         [double(value) for value in (1, 2, 1, 3, 1, 2)])
        self.assertEqual([1, 2, 3, 2], calls)
        self.assertEqual('double', double.__name__)

    def test_zero_disables_caching(self):
        @lru(maxsize=0)
        def identity(value):
            return object()

        self.assertIsNot(identity(1), identity(1))

    def test_rejects_invalid_capacity(self):
        with self.assertRaises(ValueError):
            lru(maxsize=-1)
        with self.assertRaises(TypeError):
            lru(maxsize=1.5)

    def test_both_fibonacci_demos(self):
        self.assertEqual(144, fib1(12))
        self.assertEqual(144, fib2(12))
