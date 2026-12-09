"""Compare Python's built-in LRU cache with a small educational decorator."""

from collections import OrderedDict
from functools import lru_cache, wraps
from operator import index


@lru_cache(maxsize=100)
def fib1(n):
    if n < 2:
        return n
    return fib1(n - 1) + fib1(n - 2)


def lru(maxsize=100):
    """Cache calls with one hashable positional argument; 0 disables caching."""
    maxsize = index(maxsize)
    if maxsize < 0:
        raise ValueError('maxsize must be non-negative')

    def decorate(function):
        if maxsize == 0:
            return function
        cache = OrderedDict()

        @wraps(function)
        def caching(param):
            if param in cache:
                cache.move_to_end(param)
                return cache[param]

            result = function(param)
            cache[param] = result
            cache.move_to_end(param)
            if len(cache) > maxsize:
                cache.popitem(last=False)
            return result

        return caching

    return decorate


@lru(maxsize=6)
def fib2(n):
    if n < 2:
        return n
    return fib2(n - 1) + fib2(n - 2)


if __name__ == '__main__':
    print('Built-in:', fib1(12))
    print(fib1.cache_info())
    print('Educational:', fib2(12))
