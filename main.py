"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "It accepted my 40-character password, saved only the first 16, "
    "then called the other 24 wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
