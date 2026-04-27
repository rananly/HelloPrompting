from __future__ import annotations

import re
from dataclasses import dataclass

from ..domain.operation import Number


class ParseError(ValueError):
    """입력 식을 해석하지 못한 경우 발생."""


@dataclass(frozen=True)
class ParsedExpression:
    left: Number
    operator: str
    right: Number


_TOKEN_RE = re.compile(
    r"""
    ^\s*
    (?P<left>[-+]?\d+(?:\.\d+)?)
    \s*
    (?P<op>[+\-*/])
    \s*
    (?P<right>[-+]?\d+(?:\.\d+)?)
    \s*$
    """,
    re.VERBOSE,
)


class ExpressionParser:
    """``"a OP b"`` 형식의 단일 이항 식만 파싱한다.

    의도적으로 매우 좁은 문법만 받아들여, 파서가 도메인 로직(연산)에 의존하지
    않도록 한다. 우선순위/괄호 등은 후속 파서에서 확장하면 된다.
    """

    def parse(self, text: str) -> ParsedExpression:
        if text is None or not str(text).strip():
            raise ParseError("빈 입력입니다.")
        match = _TOKEN_RE.match(text)
        if not match:
            raise ParseError(f"식을 해석할 수 없습니다: {text!r}")
        left = self._to_number(match.group("left"))
        right = self._to_number(match.group("right"))
        return ParsedExpression(left=left, operator=match.group("op"), right=right)

    @staticmethod
    def _to_number(raw: str) -> Number:
        return float(raw) if "." in raw else int(raw)
