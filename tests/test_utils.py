import pytest

from my_adb_prj.utils import format_value, print_f


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (10, "value=10"),
        (0, "value=0"),
        (-5, "value=-5"),
        ("abc", "value=abc"),
        ("", "value="),
        (None, "value=None"),
    ],
)
def test_format_value(value, expected):
    assert format_value(value) == expected


def test_format_value_returns_str():
    assert isinstance(format_value(10), str)


@pytest.mark.parametrize("value", [10, "abc", None])
def test_print_f_prints_formatted_value(value, capsys):
    result = print_f(value)

    assert result is None
    assert capsys.readouterr().out == format_value(value) + "\n"
