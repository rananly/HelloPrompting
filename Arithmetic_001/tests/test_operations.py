import pytest

from arithmetic import add, subtract, multiply, divide, DivisionByZeroError
from arithmetic.domain import Add, Subtract, Multiply, Divide


class TestAdd:
    def test_two_positive_integers(self):
        assert add(2, 3) == 5

    def test_negative_and_positive(self):
        assert add(-4, 1) == -3

    def test_floats(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_class_form_matches_function(self):
        assert Add().apply(7, 8) == add(7, 8)


class TestSubtract:
    def test_basic(self):
        assert subtract(10, 4) == 6

    def test_negative_result(self):
        assert subtract(3, 5) == -2

    def test_floats(self):
        assert subtract(1.5, 0.25) == pytest.approx(1.25)

    def test_class_form_matches_function(self):
        assert Subtract().apply(9, 1) == subtract(9, 1)


class TestMultiply:
    def test_basic(self):
        assert multiply(4, 5) == 20

    def test_by_zero(self):
        assert multiply(123, 0) == 0

    def test_negative(self):
        assert multiply(-3, 4) == -12

    def test_class_form_matches_function(self):
        assert Multiply().apply(6, 7) == multiply(6, 7)


class TestDivide:
    def test_basic_returns_float(self):
        result = divide(10, 4)
        assert result == 2.5
        assert isinstance(result, float)

    def test_integer_division_result(self):
        assert divide(9, 3) == 3

    def test_negative(self):
        assert divide(-9, 3) == -3

    def test_zero_divisor_raises_domain_error(self):
        with pytest.raises(DivisionByZeroError) as exc_info:
            divide(5, 0)
        assert exc_info.value.dividend == 5

    def test_zero_divisor_raises_via_class(self):
        with pytest.raises(DivisionByZeroError):
            Divide().apply(1.5, 0)

    def test_zero_divided_by_nonzero_is_zero(self):
        assert divide(0, 5) == 0
