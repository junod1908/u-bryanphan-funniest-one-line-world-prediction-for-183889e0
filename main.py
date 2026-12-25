#!/usr/bin/env python3
"""Write the one-line world prediction to /output/entry.txt."""

import os

LINE = "By 2030, my landlord's presence sensor bills me $22 every time I sneeze, because the lease counts a sneeze as an unregistered guest."


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line length {len(LINE)} out of range 1..180"
    assert "\n" not in LINE, "line must not contain a newline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
