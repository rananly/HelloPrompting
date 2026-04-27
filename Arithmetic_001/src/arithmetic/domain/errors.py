class ArithmeticDomainError(Exception):
    """도메인 레이어에서 발생하는 모든 오류의 공통 상위 타입."""


class DivisionByZeroError(ArithmeticDomainError):
    """0으로 나누기를 시도했을 때 발생.

    표준 ``ZeroDivisionError``를 그대로 노출하지 않고 도메인 예외로 감싸서
    상위 레이어가 도메인 규칙을 어겼다는 의미를 명시적으로 다루도록 한다.
    """

    def __init__(self, dividend: float):
        super().__init__(f"0으로 나눌 수 없습니다 (피제수={dividend}).")
        self.dividend = dividend
