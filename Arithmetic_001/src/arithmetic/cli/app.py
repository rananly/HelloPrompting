from __future__ import annotations

import sys
from typing import Iterable, Optional, Sequence

from ..domain.errors import DivisionByZeroError
from ..services.calculator import Calculator
from ..services.expression_parser import ExpressionParser, ParseError

PROMPT = "calc> "
EXIT_COMMANDS = {"exit", "quit", "q"}


def _format(value: float) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _evaluate_once(
    expression: str,
    calculator: Calculator,
    parser: ExpressionParser,
) -> str:
    parsed = parser.parse(expression)
    result = calculator.compute(parsed.left, parsed.operator, parsed.right)
    return _format(result)


def _run_repl(stdin: Iterable[str], stdout) -> int:
    calculator = Calculator()
    parser = ExpressionParser()
    for raw in stdin:
        line = raw.strip()
        if not line:
            continue
        if line.lower() in EXIT_COMMANDS:
            break
        try:
            stdout.write(_evaluate_once(line, calculator, parser) + "\n")
        except DivisionByZeroError as exc:
            stdout.write(f"오류: {exc}\n")
        except ParseError as exc:
            stdout.write(f"입력 오류: {exc}\n")
        except ValueError as exc:
            stdout.write(f"오류: {exc}\n")
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    """엔트리 포인트.

    - 인자가 있으면 그대로 한 번 평가 후 종료 (`python -m arithmetic "1 + 2"`).
    - 인자가 없으면 표준 입력으로 REPL 실행.
    """
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        expression = " ".join(args)
        try:
            print(_evaluate_once(expression, Calculator(), ExpressionParser()))
            return 0
        except DivisionByZeroError as exc:
            print(f"오류: {exc}", file=sys.stderr)
            return 2
        except (ParseError, ValueError) as exc:
            print(f"오류: {exc}", file=sys.stderr)
            return 1
    return _run_repl(sys.stdin, sys.stdout)
