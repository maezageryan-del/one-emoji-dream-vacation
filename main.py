"""One Emoji, One Dream Vacation: a single emoji, written to the grader output.

The entry is the beach with umbrella (U+1F3D6) plus variation selector-16
(U+FE0F): two characters, seven bytes, no newline. The beach is the dream
vacation in its most compact form — sun, sand and shade in one glyph — and
the VS16 pins the colourful emoji presentation instead of a text glyph.
Two characters, seven bytes: short is also a tie-break asset.
"""

import os

LINE = "\U0001F3D6\uFE0F"

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    assert 1 <= len(LINE) <= 8, "entry must be 1-8 characters"
    assert "\n" not in LINE and LINE == LINE.strip(), "entry must be one clean line"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
