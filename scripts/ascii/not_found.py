#!/usr/bin/env python3
"""Generate src/lib/ascii/notFound.txt (minimal 404 with a searching satellite)."""

from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "src/lib/ascii/notFound.txt"
W = 41

FOUR = [
    " _  _   ",
    "| || |  ",
    "| || |_ ",
    "|__   _|",
    "   |_|  ",
]

ZERO = [
    "  ___  ",
    " / _ \\ ",
    "| | | |",
    "| |_| |",
    " \\___/ ",
]

ART = [f"{a} {b} {c}".center(W) for a, b, c in zip(FOUR, ZERO, FOUR)]


def make_frame(sat_x: int, ping: bool) -> str:
    sky = [" "] * W
    beam = [" "] * W
    for i, ch in enumerate("-o-"):
        c = sat_x - 1 + i
        if 0 <= c < W:
            sky[c] = ch
    if ping and 0 <= sat_x < W:
        beam[sat_x] = "?"

    return "\n".join(["".join(sky), "".join(beam), *ART])


def main() -> None:
    xs = list(range(8, 32)) + list(range(32, 8, -1))
    frames = [make_frame(x, i % 8 in (0, 1)) for i, x in enumerate(xs)]
    OUT.write_text("\n---\n".join(frames) + "\n", encoding="utf-8")
    print(f"Wrote {len(frames)} frames to {OUT}")


if __name__ == "__main__":
    main()
