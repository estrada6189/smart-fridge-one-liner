"""What Your Smart Fridge Judges You For at 2 AM — make.fun one-liner entry.

Writes one line (1-180 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt.
"""

import os

LINE = (
    "Family update, 2 AM, fourth opening: he took Dad's last slice of "
    "pizza, put the empty box back, and closed me gently like that made "
    "it a secret."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
