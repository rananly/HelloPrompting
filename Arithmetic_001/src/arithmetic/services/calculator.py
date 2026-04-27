from __future__ import annotations

from typing import Dict

from ..domain.operation import Operation, Number
from ..domain.add import Add
from ..domain.subtract import Subtract
from ..domain.multiply import Multiply
from ..domain.divide import Divide


class Calculator:
    """연산자 기호와 :class:`Operation` 구현체를 매핑해 실행한다.

    새 연산을 추가하려면 :meth:`register`로 ``symbol -> Operation``을
    등록하기만 하면 된다. (Open/Closed: 기존 코드 수정 없이 확장 가능.)
    """

    def __init__(self, operations: Dict[str, Operation] | None = None):
        if operations is None:
            operations = {
                Add.symbol: Add(),
                Subtract.symbol: Subtract(),
                Multiply.symbol: Multiply(),
                Divide.symbol: Divide(),
            }
        self._ops: Dict[str, Operation] = dict(operations)

    def register(self, symbol: str, operation: Operation) -> None:
        self._ops[symbol] = operation

    def supports(self, symbol: str) -> bool:
        return symbol in self._ops

    def compute(self, a: Number, symbol: str, b: Number) -> Number:
        if symbol not in self._ops:
            raise ValueError(f"지원하지 않는 연산자: {symbol!r}")
        return self._ops[symbol].apply(a, b)
