import io

from arithmetic.cli.app import _run_repl, main


def test_repl_evaluates_and_handles_errors():
    stdin = io.StringIO("1 + 2\n8 / 0\nabc\nexit\n")
    stdout = io.StringIO()
    rc = _run_repl(stdin, stdout)
    out = stdout.getvalue().splitlines()
    assert rc == 0
    assert out[0] == "3"
    assert "0으로 나눌 수 없습니다" in out[1]
    assert out[2].startswith("입력 오류")


def test_main_with_argv_success(capsys):
    rc = main(["6", "*", "7"])
    captured = capsys.readouterr()
    assert rc == 0
    assert captured.out.strip() == "42"


def test_main_with_argv_division_by_zero(capsys):
    rc = main(["1", "/", "0"])
    captured = capsys.readouterr()
    assert rc == 2
    assert "0으로 나눌 수 없습니다" in captured.err


def test_main_with_argv_parse_error(capsys):
    rc = main(["bad", "expr"])
    captured = capsys.readouterr()
    assert rc == 1
    assert captured.err.startswith("오류")
