"""One line to the boss, slide-theft edition."""

import os


LINE = (
    "Congrats on presenting my idea at the all-hands — "
    "next time at least change my Calibri before you put your name on my slide."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
