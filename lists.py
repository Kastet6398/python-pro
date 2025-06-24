from typing import List
from numbers import Number


def calculate_average(a: List[Number]) -> float:
    if not isinstance(a, list):
        raise TypeError("Argument must be a list of numbers")

    if len(a) == 0:
        raise ValueError("List cannot be empty")

    return sum(a) / len(a)


def common_items(list1: list, list2: list) -> list:
    if not isinstance(list1, list) or not isinstance(list2, list):
        raise TypeError("Both arguments must be lists")

    return [x for x in list1 if x in list2]
