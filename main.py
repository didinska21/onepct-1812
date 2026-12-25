#!/usr/bin/env python3
"""Write the phone's last words at 1% battery to /output/entry.txt."""

import os

LINE = (
    "1%. You spent 47 minutes watching a stranger rank gas-station "
    "sandwiches, ignored my 20% warning, and now want last words. The egg "
    "one won."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
