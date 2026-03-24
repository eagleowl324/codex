from __future__ import annotations

import argparse
from typing import List, Sequence


def generate_gugudan(start: int = 2, end: int = 9, limit: int = 9) -> List[str]:
    """Generate a 구구단 (multiplication table) as a list of formatted lines.

    Parameters
    ----------
    start:
        The first 단 (multiplicand) to include. Defaults to ``2``.
    end:
        The last 단 (multiplicand) to include. Defaults to ``9``.
    limit:
        The maximum multiplier for each 단. Defaults to ``9``.

    Returns
    -------
    List[str]
        A list of strings where each entry is formatted as ``"a x b = c"``.

    Raises
    ------
    ValueError
        If ``start`` or ``end`` are not positive, ``limit`` is less than 1,
        or ``start`` is greater than ``end``.
    """

    if start <= 0 or end <= 0:
        raise ValueError("start and end must be positive integers")
    if limit <= 0:
        raise ValueError("limit must be at least 1")
    if start > end:
        raise ValueError("start must be less than or equal to end")

    lines: List[str] = []
    for dan in range(start, end + 1):
        for i in range(1, limit + 1):
            lines.append(f"{dan} x {i} = {dan * i}")
    return lines


def render_gugudan(lines: Sequence[str]) -> str:
    """Join gugudan lines into a newline-separated string."""

    return "\n".join(lines)


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Print a 구구단 multiplication table")
    parser.add_argument("--start", type=int, default=2, help="첫 번째 단 (default: 2)")
    parser.add_argument("--end", type=int, default=9, help="마지막 단 (default: 9)")
    parser.add_argument(
        "--limit", type=int, default=9, help="각 단의 마지막 곱해지는 수 (default: 9)")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    lines = generate_gugudan(start=args.start, end=args.end, limit=args.limit)
    print(render_gugudan(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
