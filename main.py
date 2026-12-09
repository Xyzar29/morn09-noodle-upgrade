"""One Instant Noodle Pack, One Genius Upgrade -- make.fun entry.

Writes a single plain-text sentence (at most 180 characters) describing
the one best real-world upgrade for a packet of instant noodles to
entry.txt in the output directory.
"""

import os

LINE = "Crack one egg into the last 60 seconds of the boil and swirl it into silk ribbons \u2014 suddenly your 30-cent noodles taste like a $12 ramen bar bowl."

MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    )
    assert LINE.strip(), "line must not be only whitespace"
    # The brief asks for one sentence: exactly one terminal full stop,
    # and no other sentence-ending punctuation inside the line.
    assert LINE.rstrip().endswith("."), "line must end with a full stop"
    assert LINE.count(".") == 1, "line must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
