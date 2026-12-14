"""Phone Battery 3% — one deadpan line from a battery on its last charge."""

import os

LINE = (
    "3% left: you abandoned $212 of essentials in your cart, "
    "then paid $19 to deliver one coffee."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character gate"
    assert len(LINE.split()) <= 25, "entry must stay within 25 words"
    assert "\n" not in LINE, "entry is a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
