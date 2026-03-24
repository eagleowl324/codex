import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from ladder_game import LadderGame


def test_requires_matching_lengths():
    with pytest.raises(ValueError):
        LadderGame(players=["A", "B"], results=["X"], seed=1)


def test_deterministic_assignment_with_seed():
    game = LadderGame(
        players=["철수", "영희", "민수"],
        results=["1등", "2등", "3등"],
        height=6,
        horizontal_prob=0.5,
        seed=42,
    )

    assert game.play() == {"철수": "2등", "영희": "1등", "민수": "3등"}


def test_render_contains_vertical_lines():
    game = LadderGame(
        players=["A", "B"],
        results=["Left", "Right"],
        height=3,
        horizontal_prob=0.0,
        seed=0,
    )

    render_output = game.render()
    # Expect one vertical line per player on each ladder row.
    assert render_output.count("|") == game.height * len(game.players)
