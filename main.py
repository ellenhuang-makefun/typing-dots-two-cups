"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "When the dots vanished, I switched the rice cooker from two cups "
    "to one: the smallest breakup I've ever catered."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
