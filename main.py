"""Print a one-line bathroom-mirror note and write it to /output/entry.txt."""

import os

NOTE = "Morning, love — coffee's in the good mug, and I hid the last two biscuits for you behind the oats. Pace yourself."


def main() -> None:
    print(NOTE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(NOTE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
