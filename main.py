"""Entry for the make.fun bounty 'Funniest One-Line World Prediction for 2030'.

Writes a single 132-character prediction line to /output/entry.txt.
"""

import os

LINE = (
    "By 2030, my landlord's presence sensor bills me $22 every time I sneeze, "
    "because the lease counts a sneeze as an unregistered guest."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line length {len(LINE)} outside 1-180"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
