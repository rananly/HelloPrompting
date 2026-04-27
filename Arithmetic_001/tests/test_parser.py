import pytest

from arithmetic.services.expression_parser import ExpressionParser, ParseError


class TestExpressionParser:
    def setup_method(self):
        self.parser = ExpressionParser()

    @pytest.mark.parametrize(
        "text,left,op,right",
        [
            ("1 + 2", 1, "+", 2),
            ("10-4", 10, "-", 4),
            ("  3 * 5 ", 3, "*", 5),
            ("9 / 2", 9, "/", 2),
            ("-3 + 4", -3, "+", 4),
            ("1.5 * 2", 1.5, "*", 2),
            ("2 + -1.25", 2, "+", -1.25),
        ],
    )
    def test_valid(self, text, left, op, right):
        parsed = self.parser.parse(text)
        assert parsed.left == left
        assert parsed.operator == op
        assert parsed.right == right

    @pytest.mark.parametrize("text", ["", "   ", "1 +", "+ 1 2", "abc", "1 ** 2", "1 + 2 + 3"])
    def test_invalid(self, text):
        with pytest.raises(ParseError):
            self.parser.parse(text)
