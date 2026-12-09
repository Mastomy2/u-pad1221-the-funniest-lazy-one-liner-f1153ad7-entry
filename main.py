#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one lazy joke, a single line of at most 200 characters,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

JOKE = "I finally cleaned my room \u2014 I moved everything six inches to the left and called it a renovation."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"joke must be 1-200 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("joke must be a single line")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
