from typing import Any


def format_value(x: Any) -> str:
    """Return the display string for ``x``, e.g. ``format_value(10) == "value=10"``."""
    return f"value={x}"


def print_f(x: Any) -> None:
    """Print ``x`` formatted with :func:`format_value`."""
    print(format_value(x))
