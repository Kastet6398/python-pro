from numbers import Number


class DivisionResult:
    def __init__(self, whole: int, remainder: int):
        self.whole = whole
        self.remainder = remainder


def square(number: Number) -> Number:
    if not isinstance(number, Number):
        raise TypeError("Argument must be numeric type")

    return number**2


def get_sum(number1: Number, number2: Number) -> Number:
    if not isinstance(number1, Number) or not isinstance(number2, Number):
        raise TypeError("Both arguments must be numeric types")

    return number1 + number2


def divide(number1: int, number2: int) -> DivisionResult:
    if not isinstance(number1, int) or not isinstance(number2, int):
        raise TypeError("Both arguments must be integers")

    if number2 == 0:
        raise ZeroDivisionError("Cannot divide by 0")

    whole = number1 // number2
    remainder = number1 % number2

    return DivisionResult(whole, remainder)
