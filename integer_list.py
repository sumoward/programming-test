"""Check whether an integer occurs exactly once in an unsorted sequence."""

EXAMPLE_INTEGERS = (
    23, 901, 78, 1927, 56, 92, 567, 987, 12, 9, 45, 1936, 76, 39, 82,
    43, 78, 901, 56, 23, 92, 43, 1927, 39, 9, 45, 567, 987, 12, 76, 82,
)


def integer_find(number, integers=EXAMPLE_INTEGERS):
    """Return whether number is present exactly once, without sorting."""
    return integers.count(number) == 1


if __name__ == "__main__":
    number = 23
    print(integer_find(number))
    number = 1936
    print(integer_find(number))
    number = 7777
    print(integer_find(number))
