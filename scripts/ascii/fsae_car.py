#!/usr/bin/env python3
"""Generate src/lib/ascii/fsaeCar.txt (FSAE car matching reference proportions)."""

from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "src/lib/ascii/fsaeCar.txt"
W = 41
H = 7

# Compact rear wing + roll hoop, taller cowl/nose stretching forward over the front wheel.
CAR_ROWS = (
    r"+-+/\              ",
    r"| |  \ o  __       ",
    r"\_|___\__/  \____  ",
    r" (W)------(W)|___] ",
)
DIP_ROWS = (
    r"+-+/\              ",
    r"| |  \ o  __       ",
    r"\_|___\__/  \___.  ",
    r" (W)------(W)|___. ",
)
CAR_W = len(CAR_ROWS[0])
WHEEL_CHARS = ("o", "+", "x")


def make_frame(
    car_x: int, wheel_idx: int, puff: int = 0, dipped: bool = False
) -> str:
    grid = [[" "] * W for _ in range(H)]

    for c in range(W):
        grid[6][c] = "="

    rows = DIP_ROWS if dipped else CAR_ROWS
    wch = WHEEL_CHARS[wheel_idx % len(WHEEL_CHARS)]
    for r_off, row in enumerate(rows):
        r = 2 + r_off
        text = row.replace("W", wch)
        for i, ch in enumerate(text):
            c = car_x + i
            if 0 <= c < W and ch != " ":
                grid[r][c] = ch

    if puff == 1:
        for dc, dr, ch in ((0, 5, "."), (-1, 5, "'")):
            c = car_x + dc
            if 0 <= c < W and grid[dr][c] == " ":
                grid[dr][c] = ch
    elif puff == 2:
        for dc, dr, ch in ((0, 5, "."), (-1, 5, "o"), (-2, 4, "."), (-3, 5, "'")):
            c = car_x + dc
            if 0 <= c < W and grid[dr][c] == " ":
                grid[dr][c] = ch
    elif puff == 3:
        for dc, dr, ch in ((0, 5, "'"), (4, 5, "."), (13, 5, ".")):
            c = car_x + dc
            if 0 <= c < W and grid[dr][c] == " ":
                grid[dr][c] = ch

    return "\n".join("".join(row) for row in grid)


def main() -> None:
    frames: list[str] = []
    wheel = 0
    stop_x = 16

    for _ in range(3):
        frames.append(make_frame(-CAR_W - 2, wheel))

    x = -CAR_W
    # Longer runway for a fast, clearly visible hard deceleration
    brake_steps = (7, 6, 5, 5, 4, 3, 2, 2, 1)
    for step in brake_steps:
        x = min(stop_x, x + step)
        wheel += 1 if step >= 2 else 0
        dipped = step <= 2
        puff = 3 if step <= 2 else 0
        frames.append(make_frame(x, wheel, puff, dipped))

    frames.append(make_frame(stop_x, wheel, 3, dipped=True))
    frames.append(make_frame(stop_x, wheel, 1, dipped=False))

    for i in range(10):
        frames.append(make_frame(stop_x, wheel, 1 if i % 4 == 0 else 0))

    x = stop_x
    launch_steps = (1, 1, 2, 2, 3, 4, 5, 6, 7)
    for step in launch_steps:
        x += step
        wheel += 1
        puff = 2 if step <= 4 else 1
        frames.append(make_frame(x, wheel, puff))

    while x < W + 2:
        x += 7
        wheel += 1
        frames.append(make_frame(x, wheel))

    for _ in range(3):
        frames.append(make_frame(W + 4, wheel))

    OUT.write_text("\n---\n".join(frames) + "\n", encoding="utf-8")
    print(f"Wrote {len(frames)} frames to {OUT}")


if __name__ == "__main__":
    main()
