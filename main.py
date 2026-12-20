#!/usr/bin/env python3
"""Print one funny sentence: the backup plan for when Wi-Fi dies."""

from pathlib import Path

LINE = (
    "If the Wi-Fi dies completely, Plan A is restarting the router; "
    "Plan B, hotspotting my phone; Plan C, one iced latte for six hours "
    "of cafe bandwidth; and Plan D, finally reading the terms I agreed "
    "to in 2019 like breaking news."
)


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            if str(target).startswith("/output"):
                raise
    print(LINE)


if __name__ == "__main__":
    main()
