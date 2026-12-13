"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
a Yelp-style review by a tired wallet rating its owner,
in at most 199 characters.
"""
import os

MAX_CHARS = 199

LINE = (
    "★☆☆☆☆ 2 a.m. gadget, three unused subscriptions, gym never "
    "visited — then he shakes me and asks where the money went."
)


def validate(text):
    """One line, non-empty, no padding, inside the cap, star-rated."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-199 characters"
    assert text.startswith("★"), "entry must open with a star rating"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
