from .operation import Operation, Number


class Subtract(Operation):
    symbol = "-"

    def apply(self, a: Number, b: Number) -> Number:
        return a - b


def subtract(a: Number, b: Number) -> Number:
    """``a - b``를 반환한다."""
    return Subtract().apply(a, b)
