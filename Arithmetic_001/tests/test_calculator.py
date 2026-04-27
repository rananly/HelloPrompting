import pytest

from arithmetic import Calculator, DivisionByZeroError
from arithmetic.domain.operation import Operation


class TestCalculatorDefaults:
    def setup_method(self):
        self.calc = Calculator()

    @pytest.mark.parametrize(
        "a,op,b,expected",
        [
            (1, "+", 2, 3),
            (5, "-", 9, -4),
            (4, "*", 6, 24),
            (8, "/", 2, 4),
        ],
    )
    def test_supported_operators(self, a, op, b, expected):
        assert self.calc.compute(a, op, b) == expected

    def test_unknown_operator_raises_value_error(self):
        with pytest.raises(ValueError):
            self.calc.compute(1, "%", 2)

    def test_divide_by_zero_propagates_domain_error(self):
        with pytest.raises(DivisionByZeroError):
            self.calc.compute(1, "/", 0)


class TestCalculatorExtensibility:
    def test_register_new_operation(self):
        class Power(Operation):
            symbol = "^"

            def apply(self, a, b):
                return a ** b

        calc = Calculator()
        assert not calc.supports("^")
        calc.register("^", Power())
        assert calc.supports("^")
        assert calc.compute(2, "^", 10) == 1024
