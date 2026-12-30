#!/usr/bin/env python3
"""Generate src/lib/ascii/jplVenusSar.txt (SAR satellite orbiting Venus)."""

from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "src/lib/ascii/jplVenusSar.txt"
W = 41
H = 7

PLANET_ROWS = [
    " " * W,
    " " * W,
    " " * W,
    "           .-----------------.           ",
    "       .-'                     '-.       ",
    "    .'                             '.    ",
    "  .'                                 '.  ",
]

ROW_BOUNDS = {}
for r, line in enumerate(PLANET_ROWS):
    non_space = [c for c, ch in enumerate(line) if ch != " "]
    if non_space:
        ROW_BOUNDS[r] = (min(non_space), max(non_space))

INTERIOR_BOUNDS = {
    4: (11, 29),
    5: (7, 33),
    6: (5, 35),
}

CLOUD_PATTERNS = {
    4: "~~          ",
    5: " ~~~        ",
    6: "~~~     ~~  ",
}

RIM_PATH = []
for r in (6, 5, 4):
    lo, hi = ROW_BOUNDS[r]
    for c in range(lo, hi + 1):
        if PLANET_ROWS[r][c] in ".-'" and c < INTERIOR_BOUNDS[r][0]:
            RIM_PATH.append((r, c))
for c in range(ROW_BOUNDS[3][0], ROW_BOUNDS[3][1] + 1):
    RIM_PATH.append((3, c))
for r in (4, 5, 6):
    lo, hi = ROW_BOUNDS[r]
    for c in range(lo, hi + 1):
        if PLANET_ROWS[r][c] in ".-'" and c > INTERIOR_BOUNDS[r][1]:
            RIM_PATH.append((r, c))

RIM_INDEX = {pos: idx for idx, pos in enumerate(RIM_PATH)}


def is_sky(r: int, c: int) -> bool:
    if r not in ROW_BOUNDS:
        return True
    lo, hi = ROW_BOUNDS[r]
    return c < lo or c > hi


def is_rim(r: int, c: int) -> bool:
    return (r, c) in RIM_INDEX


def orbit_y(x: int) -> int:
    if x <= 3:
        return 3
    if x <= 7:
        return 2
    if x <= 11:
        return 1
    if x <= 29:
        return 0
    if x <= 33:
        return 1
    if x <= 37:
        return 2
    return 3


def main() -> None:
    orbit_coords = [(x, orbit_y(x)) for x in range(-1, W + 11)]
    sequence = [None, None] + orbit_coords + [None] * 5  # 60 frames total

    frames = []
    last_trail_start = None
    for tick, sat_pos in enumerate(sequence):
        grid = [list(r) for r in PLANET_ROWS]

        drift = tick // 5
        for r, (lo, hi) in INTERIOR_BOUNDS.items():
            pat = CLOUD_PATTERNS[r]
            plen = len(pat)
            for c in range(lo, hi + 1):
                ch = pat[(c + drift + (r - 4) * 4) % plen]
                if ch != " ":
                    grid[r][c] = ch

        if sat_pos is not None:
            sx, sy = sat_pos

            for i, ch in enumerate("-o-"):
                c = sx - 1 + i
                if 0 <= c < W and is_sky(sy, c):
                    grid[sy][c] = ch

            hit_indices = []
            for offset in (0, 2):
                for d in range(1, 5):
                    r = sy + d
                    c = sx - d - offset
                    if r >= H or c < 0 or c >= W:
                        break
                    if is_sky(r, c):
                        grid[r][c] = "/"
                    else:
                        for w in (-1, 0, 1):
                            sc = c + w
                            if 0 <= sc < W and is_rim(r, sc):
                                grid[r][sc] = ":"
                                hit_indices.append(RIM_INDEX[(r, sc)])
                        break

            if hit_indices:
                trail_end = min(hit_indices)
                trail_start = max(0, trail_end - 6)
                last_trail_start = trail_start
                for ti in range(trail_start, trail_end):
                    tr, tc = RIM_PATH[ti]
                    if grid[tr][tc] != ":":
                        grid[tr][tc] = "."
            elif last_trail_start is not None and sx > W // 2:
                last_trail_start += 1
                if last_trail_start < len(RIM_PATH):
                    for ti in range(last_trail_start, len(RIM_PATH)):
                        tr, tc = RIM_PATH[ti]
                        grid[tr][tc] = "."
                else:
                    last_trail_start = None
        else:
            last_trail_start = None

        frames.append("\n".join("".join(row) for row in grid))

    OUT.write_text("\n---\n".join(frames) + "\n", encoding="utf-8")
    print(f"Wrote {len(frames)} frames to {OUT}")


if __name__ == "__main__":
    main()
