"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner (<=140 chars) to entry.txt.
"""

import os

LINE = (
    "Deploying Friday: production accepted my code, asked for an "
    "emergency contact, and listed my weekend as next of kin."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.isascii(), "ASCII only: smaller bytes win an exact tie"
    text.encode("utf-8")  # raises if not encodable as UTF-8

    if os.environ.get("OUTPUT_PATH"):
        out_path = os.environ["OUTPUT_PATH"]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    elif os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_path = os.path.join("output", "entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
