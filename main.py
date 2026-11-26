#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one fortune-cookie line to /output/entry.txt.
Line (74 chars, sealed gate 1-120): the `temp` variable prophecy.
"""

import os

LINE = "A variable you named `temp` will outlive you and be renamed in your honor."


def main():
    # Guards: sealed gate 1-120 chars, backticks around `temp` must survive.
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} outside 1-120"
    assert LINE.count("`") == 2, "backticks around temp lost"
    assert LINE == LINE.strip(), "leading/trailing whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read-back verification: byte-for-byte, no trailing newline.
    with open(path, "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt mismatch"
    assert not data.endswith(b"\n"), "trailing newline"


if __name__ == "__main__":
    main()
