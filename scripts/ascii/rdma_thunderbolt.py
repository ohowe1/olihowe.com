#!/usr/bin/env python3
"""Generate src/lib/ascii/rdmaThunderbolt.txt (two Macs exchanging RDMA bursts)."""

from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "src/lib/ascii/rdmaThunderbolt.txt"
LANE_WIDTH = 19
TOP_PATTERN = "====..==.."
BOT_PATTERN = "====..==.."
FRAMES = 10


def make_frame(f: int) -> str:
    plen = len(TOP_PATTERN)
    top = "".join(TOP_PATTERN[(i - f + plen * 10) % plen] for i in range(LANE_WIDTH))
    bot = "".join(BOT_PATTERN[(i + f + 2) % plen] for i in range(LANE_WIDTH))
    return "\n".join(
        [
            "+-------+                       +-------+",
            f"|       |  {top}  |       |",
            "| mac 1 |                       | mac 2 |",
            f"|       |  {bot}  |       |",
            "+-------+                       +-------+",
        ]
    )


def main() -> None:
    frames = [make_frame(f) for f in range(FRAMES)]
    OUT.write_text("\n---\n".join(frames) + "\n", encoding="utf-8")
    print(f"Wrote {len(frames)} frames to {OUT}")


if __name__ == "__main__":
    main()
