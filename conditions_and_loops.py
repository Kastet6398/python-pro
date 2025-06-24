from typing import List
from numbers import Number


def even_or_odd(number: int):
    if not isinstance(number, int):
        raise TypeError("Argument must be an integer")

    if number % 2 == 0:
        print("Парне")
    else:
        print("Непарне")


def filter_even(a: List[Number]) -> List[Number]:
    if not isinstance(a, list):
        raise TypeError("Argument must be a list of integers")

    return [x for x in a if not x % 2]
