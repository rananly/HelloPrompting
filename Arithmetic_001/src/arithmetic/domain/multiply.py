from .operation import Operation, Number


class Multiply(Operation):
    symbol = "*"

    def apply(self, a: Number, b: Number) -> Number:
        return a * b


def multiply(a: Number, b: Number) -> Number:
    """두 수의 곱을 반환한다."""
    return Multiply().apply(a, b)
