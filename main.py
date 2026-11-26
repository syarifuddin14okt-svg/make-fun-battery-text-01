#!/usr/bin/env python3
"""The Battery's Last Text to Its Charger.

Writes the battery's final message to /output/entry.txt as one line of
plain text (at most 200 characters), in the battery's own voice.
"""

import os

LINE = (
    "You left me at 4% all day, then plugged me in at midnight "
    "and unplugged me at 61%. I hope your alarm dies too."
)


def verify_output() -> None:
    """Read the written file back as bytes and confirm it is exactly LINE."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt does not match LINE"
    assert len(LINE) <= 200, "line exceeds the 200-character gate"
    assert "\n" not in LINE, "line must be a single line"
    print(f"verified: {len(LINE)} chars, sha256 {__import__('hashlib').sha256(data).hexdigest()}")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    verify_output()


if __name__ == "__main__":
    main()
