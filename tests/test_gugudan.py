import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from gugudan import generate_gugudan, render_gugudan


def test_generate_default_range():
    lines = generate_gugudan()
    # Default range 2-9 with limit 9 produces 8 * 9 lines.
    assert len(lines) == 72
    assert lines[0] == "2 x 1 = 2"
    assert lines[-1] == "9 x 9 = 81"


def test_generate_custom_range_and_limit():
    lines = generate_gugudan(start=3, end=5, limit=3)
    assert lines == [
        "3 x 1 = 3",
        "3 x 2 = 6",
        "3 x 3 = 9",
        "4 x 1 = 4",
        "4 x 2 = 8",
        "4 x 3 = 12",
        "5 x 1 = 5",
        "5 x 2 = 10",
        "5 x 3 = 15",
    ]


def test_invalid_parameters_raise():
    with pytest.raises(ValueError):
        generate_gugudan(start=0, end=2)
    with pytest.raises(ValueError):
        generate_gugudan(start=2, end=1)
    with pytest.raises(ValueError):
        generate_gugudan(start=2, end=3, limit=0)


def test_render_joins_with_newlines():
    lines = ["2 x 1 = 2", "2 x 2 = 4"]
    output = render_gugudan(lines)
    assert output == "2 x 1 = 2\n2 x 2 = 4"
