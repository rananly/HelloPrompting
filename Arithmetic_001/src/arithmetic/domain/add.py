from .operation import Operation, Number


class Add(Operation):
    symbol = "+"

    def apply(self, a: Number, b: Number) -> Number:
        return a + b


def add(a: Number, b: Number) -> Number:
    """두 수의 합을 반환한다."""
    return Add().apply(a, b)
