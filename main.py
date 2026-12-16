"""2 A.M. Bank Text: one line from the account itself."""

import os

TEXT = (
    "2:11 AM: $212 for a life-size glow-in-the-dark skeleton named Greg. "
    "Balance: $9.04, rent due Friday. "
    "I approved it, but he's the only one of us with a spine now."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 179
    assert "\n" not in TEXT
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
