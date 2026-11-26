#!/usr/bin/env python3
"""The Printer Apology — writes one apology line to /output/entry.txt."""

LINE = "Sorry I jammed. You fed me paper so cheap it apologized first, then kicked me for believing it."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
