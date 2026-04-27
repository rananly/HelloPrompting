from .operation import Operation, Number
from .errors import DivisionByZeroError


class Divide(Operation):
    symbol = "/"

    def apply(self, a: Number, b: Number) -> float:
        if b == 0:
            raise DivisionByZeroError(a)
        return a / b


def divide(a: Number, b: Number) -> float:
    """``a / b``를 반환한다. ``b == 0``이면 :class:`DivisionByZeroError`."""
    return Divide().apply(a, b)
