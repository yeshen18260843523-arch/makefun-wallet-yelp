"""One-line entry: your wallet's Yelp review of you."""

import os

SENTENCE = (
    "★★☆☆☆ — he ignored me all month, then at 2:17 a.m. bought a $43 phone "
    "case for a phone he doesn't own and called it 'basically free with "
    "points.'"
)
MAX_CHARS = 199
REQUIRED_MARKERS = ("★★☆☆☆",)


def validate(text):
    """Check the review is present, one line, in budget, and star-rated."""
    if text is None or text.strip() == "":
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry has {len(text)} chars; max is {MAX_CHARS}")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError(f"entry must contain {marker!r}")
    return text


def main():
    review = validate(SENTENCE)
    target = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(review)
    print(review)


if __name__ == "__main__":
    main()
