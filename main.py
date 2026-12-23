"""Empty Mug, 3 PM: One Text, 160 Characters.

One line, at most 160 characters, written to entry.txt.
The line: the empty mug's 3 PM text: fake sips, a squeaking straw, and a refill bargain.
"""
import os

TEXT = (
    "3:00 PM. You have fake-sipped me three times and the straw squeaked loud enough for the whole row - refill me and I will pretend that sound was not you."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
