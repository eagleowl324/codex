"""Command-line ladder game (사다리 타기).

This module provides a :class:`LadderGame` that can generate a textual
representation of a ladder and compute the resulting assignment between
players and outcomes.  A small command line interface is included so the
script can be invoked directly.
"""
from __future__ import annotations

import argparse
import random
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Mapping, Optional, Sequence


@dataclass
class LadderGame:
    """Generate and play a ladder ("사다리 타기") game.

    Parameters
    ----------
    players:
        Ordered list of player names at the top of the ladder.
    results:
        Ordered list of results (prizes, missions, etc.) placed at the bottom
        of the ladder.
    height:
        Number of rows in the ladder.  Higher values create more rungs and thus
        more opportunities to change lanes.
    horizontal_prob:
        Probability of inserting a rung between two neighbouring vertical
        lines on any given row.  The value is clamped between 0 and 1.
    seed:
        Optional random seed used to make runs deterministic.
    """

    players: Sequence[str]
    results: Sequence[str]
    height: int = 10
    horizontal_prob: float = 0.3
    seed: Optional[int] = None
    _board: List[List[bool]] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        if len(self.players) < 2:
            raise ValueError("At least two players are required.")
        if len(self.players) != len(self.results):
            raise ValueError("players and results must have the same length.")
        if self.height <= 0:
            raise ValueError("height must be positive.")
        if not 0 <= self.horizontal_prob <= 1:
            raise ValueError("horizontal_prob must be between 0 and 1.")

        rng = random.Random(self.seed)
        self._board = []
        for _ in range(self.height):
            row: List[bool] = []
            previous_rung = False
            for _ in range(len(self.players) - 1):
                place_rung = False
                if not previous_rung and rng.random() < self.horizontal_prob:
                    place_rung = True
                row.append(place_rung)
                previous_rung = place_rung
            self._board.append(row)

    @property
    def board(self) -> List[List[bool]]:
        """Return a deep copy of the ladder board for inspection/testing."""

        return [row.copy() for row in self._board]

    def play(self) -> Mapping[str, str]:
        """Return a mapping from player name to final result."""

        assignments: Dict[str, str] = {}
        for index, player in enumerate(self.players):
            final_col = self._follow_path(index)
            assignments[player] = self.results[final_col]
        return assignments

    def _follow_path(self, start_col: int) -> int:
        col = start_col
        for row in self._board:
            # Move left if there is a rung connecting from the left
            if col > 0 and row[col - 1]:
                col -= 1
            # Otherwise move right if there is a rung starting at this column
            elif col < len(row) and row[col]:
                col += 1
        return col

    # Public API ---------------------------------------------------------
    def render(self, show_labels: bool = True) -> str:
        """Return an ASCII representation of the ladder."""

        ladder_lines: List[str] = []
        width = len(self.players) * 2 - 1

        if show_labels:
            ladder_lines.append(self._format_labels(self.players))

        for row in self._board:
            chars = [" " for _ in range(width)]
            for idx in range(len(self.players)):
                chars[idx * 2] = "|"
            for idx, has_rung in enumerate(row):
                if has_rung:
                    chars[idx * 2 + 1] = "-"
            ladder_lines.append("".join(chars))

        if show_labels:
            ladder_lines.append(self._format_labels(self.results))

        return "\n".join(ladder_lines)

    def _format_labels(self, labels: Sequence[str]) -> str:
        cell_width = max(3, max(len(label) for label in labels))
        padded = [label.center(cell_width) for label in labels]
        spacer = " "
        return spacer.join(padded)


def _parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Play a ladder (사다리 타기) game")
    parser.add_argument(
        "players",
        nargs="*",
        help="Player names in top-to-bottom order. If omitted, use --players-file.",
    )
    parser.add_argument(
        "--results",
        nargs="*",
        help="Results in left-to-right order at the bottom of the ladder.",
    )
    parser.add_argument(
        "--players-file",
        type=argparse.FileType("r", encoding="utf8"),
        help="File containing one player per line.",
    )
    parser.add_argument(
        "--results-file",
        type=argparse.FileType("r", encoding="utf8"),
        help="File containing one result per line.",
    )
    parser.add_argument("--height", type=int, default=10, help="Number of ladder rows.")
    parser.add_argument(
        "--probability",
        type=float,
        default=0.3,
        help="Probability of drawing a rung between two columns on each row.",
    )
    parser.add_argument("--seed", type=int, default=None, help="Optional random seed.")
    return parser.parse_args(argv)


def _read_list_from_file(handle: Optional[Iterable[str]]) -> List[str]:
    if handle is None:
        return []
    return [line.rstrip("\n") for line in handle if line.strip()]


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = _parse_args(argv)

    players: List[str]
    if args.players:
        players = list(args.players)
    else:
        players = _read_list_from_file(args.players_file)

    results: List[str]
    if args.results:
        results = list(args.results)
    else:
        results = _read_list_from_file(args.results_file)

    if not players:
        raise SystemExit("No players provided. Use positional arguments or --players-file.")
    if not results:
        raise SystemExit("No results provided. Use --results or --results-file.")

    game = LadderGame(
        players=players,
        results=results,
        height=args.height,
        horizontal_prob=args.probability,
        seed=args.seed,
    )

    print(game.render())
    print()
    assignments = game.play()
    for player in players:
        print(f"{player} -> {assignments[player]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
