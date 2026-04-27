from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Union

Number = Union[int, float]


class Operation(ABC):
    """이항(二項) 연산 추상.

    모든 연산은 두 수를 입력받아 하나의 수를 반환한다. 새 연산을 추가하려면
    이 클래스를 상속하고 ``symbol``과 ``apply``만 정의하면 된다.
    """

    symbol: str = ""

    @abstractmethod
    def apply(self, a: Number, b: Number) -> Number:
        """연산 결과를 반환한다."""

    def __call__(self, a: Number, b: Number) -> Number:
        return self.apply(a, b)
